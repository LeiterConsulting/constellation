import json
from pathlib import Path
import sys
import types
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'splunk/constellation/bin'))
splunk = types.ModuleType('splunk')
rest = types.ModuleType('splunk.rest')
application = types.ModuleType('splunk.persistconn.application')
application.PersistentServerConnectionApplication = object
class RESTException(Exception):
    def __init__(self, status): self.statusCode = status
rest.RESTException = RESTException
splunk.rest = rest
with patch.dict(sys.modules, {'splunk':splunk,'splunk.rest':rest,'splunk.persistconn':types.ModuleType('splunk.persistconn'),'splunk.persistconn.application':application}):
    import constellation_handler as handler
    import mcp_pilot_settings as pilot_settings
    import aitk_inference_handler as inference_handler
    import openai_private_handler as private_handler


class HandlerBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.handler = handler.ConstellationHandler('driver','args')
    def request(self, **changes):
        value={'method':'GET','path_info':'settings','session':{'user':'fixture-user','authtoken':'fixture-session'}}
        value.update(changes)
        with patch('connection_store.ConnectionPreferences.read', return_value=None), patch.object(handler.CredentialStore, 'key_access', return_value={'canWrite': True}), patch.object(handler.SearchService, 'shared_aitk_status', return_value={'available': False, 'connection': ''}):
            return self.handler.handle(json.dumps(value))
    def test_authentication_is_required(self):
        self.assertEqual(self.request(session={})['status'],401)
    def test_unknown_methods_are_rejected(self):
        self.assertEqual(self.request(method='DELETE')['status'],404)
    def test_unconfigured_settings_have_no_secret(self):
        with patch('openai_connection.OpenAIStoreProxy.read',return_value=None):
            result=self.request()
        self.assertEqual(result['status'],200)
        self.assertFalse(result['payload']['keyConfigured'])
        self.assertEqual(result['headers']['Cache-Control'],'no-store')

    def test_optional_shared_metadata_failure_does_not_break_other_settings(self):
        from test_provider_service import Store
        from provider_service import ProviderService, ProviderError
        runtime = handler.SearchService('fixture-user', 'fixture-session')
        with patch.object(runtime, 'shared_aitk_status', side_effect=ProviderError('fixture-native-error', 503)):
            result = ProviderService(Store(), runtime=runtime).settings()
        self.assertEqual(result['aitkAccess'], {'available': False, 'connection': '', 'unavailable': True})
        self.assertNotIn('fixture-native-error', json.dumps(result))
    def test_internal_exceptions_are_never_echoed(self):
        with patch('openai_connection.OpenAIStoreProxy.read',side_effect=ValueError('fixture-secret-value')):
            result=self.request()
        self.assertEqual(result['status'],500)
        self.assertNotIn('fixture-secret-value',json.dumps(result))
    def test_authoring_failure_returns_numerical_recovery_evidence(self):
        error=handler.ProviderError('Previous dashboard preserved.',422,'studio_validation')
        error.validation_error='Use the existing chart ID.'
        error.recovery={'modelCalls':3,'queryChecks':2,'maximumModelCalls':3,'maximumQueryChecks':16,'seconds':12.5}
        with patch.object(handler.AgentService,'assist',side_effect=error):
            result=self.request(method='POST',path_info='author',payload='{}')
        self.assertEqual(result['status'],422)
        self.assertEqual(result['payload']['recovery'],error.recovery)
        self.assertEqual(result['headers']['Cache-Control'],'no-store')
    def test_platform_missing_credential_is_unconfigured(self):
        store=handler.CredentialStore('fixture-user','fixture-session')
        with patch.object(handler.splunk.rest,'simpleRequest',side_effect=RESTException(404),create=True):
            self.assertIsNone(store.read())


class PilotSettingsHandlerTests(unittest.TestCase):
    setUp = HandlerBoundaryTests.setUp
    request = HandlerBoundaryTests.request

    # Exercise the workspace entry point while keeping Splunk REST and the file synthetic.
    SETTINGS = {
        'mode': 'authoring', 'allowed_users': 'fixture-user', 'allowed_index': '',
        'web_base': 'https://splunk.example.test/en-US',
        'authoring_provider': 'openai', 'authoring_route': 'https://api.openai.com/v1',
        'authoring_model': 'fixture-model', 'authoring_receipt_limit': '12',
    }

    def pilot(self, method='GET', fields=None, roles=('admin',), acl_overrides=None, readback=True):
        persisted = self.SETTINGS.copy()
        calls = []
        acl = {'app': 'constellation', 'sharing': 'app', 'owner': 'nobody',
               'perms': {'read': ['admin', ''], 'write': ['admin']}}
        acl.update(acl_overrides or {})

        def native(path, method='GET', fields=None, optional=False):
            calls.append((path, method))
            if path == '/services/authentication/current-context':
                return {'entry': [{'content': {'username': 'fixture-user', 'roles': list(roles)}}]}
            if path == '/services/server/settings':
                return {'entry': [{'content': {'enableSplunkWebSSL': '0', 'httpport': '8000',
                                                'pass4SymmKey': 'synthetic-secret'}}]}
            self.assertEqual(path, pilot_settings.POLICY_PATH)
            if method == 'POST' and readback:
                persisted.update(fields)
            return {'entry': [{'name': 'pilot', 'acl': acl, 'content': persisted.copy()}]}

        with patch.object(handler.SearchService, 'request', side_effect=native), \
                patch.object(pilot_settings, 'read_fields', side_effect=lambda: persisted.copy()):
            result = self.request(method=method, path_info='mcp_pilot_settings',
                                  payload=json.dumps({'settings': fields}) if fields is not None else '')
        return result, calls, persisted

    def test_pilot_admin_sees_effective_policy_and_only_safe_listener_metadata(self):
        response, _, _ = self.pilot()
        self.assertEqual(response['status'], 200)
        self.assertEqual(response['payload']['settings'], self.SETTINGS)
        self.assertEqual(response['payload']['web'], {'scheme': 'http', 'port': 8000})
        self.assertNotIn('synthetic-secret', json.dumps(response))

    def test_pilot_nonadmin_cannot_read_or_save_and_unsafe_acl_blocks_access(self):
        for method, status in (('GET', 200), ('POST', 403)):
            with self.subTest(method=method):
                response, calls, _ = self.pilot(method, self.SETTINGS if method == 'POST' else None, roles=('user',))
                self.assertEqual(response['status'], status)
                self.assertEqual(len(calls), 1)
                if method == 'GET':
                    self.assertEqual(response['payload'], {'canManage': False})
        response, calls, _ = self.pilot('POST', self.SETTINGS, acl_overrides={
            'perms': {'read': ['*'], 'write': ['admin']},
        })
        self.assertEqual(response['status'], 503)
        self.assertNotIn('POST', [method for _, method in calls])

    def test_invalid_pilot_fields_name_the_field_and_do_not_write(self):
        for field, value in (
            ('web_base', 'http://splunk.example.test/en-US'), ('mode', 'unrecognized'),
            ('authoring_route', 'https://api.example.test/v1'), ('authoring_receipt_limit', '33'),
        ):
            with self.subTest(field=field):
                response, calls, persisted = self.pilot('POST', dict(self.SETTINGS, **{field: value}))
                self.assertEqual(response['status'], 422)
                self.assertIn(field, response['payload']['fieldErrors'])
                self.assertNotIn('POST', [method for _, method in calls])
                self.assertEqual(persisted, self.SETTINGS)

    def test_pilot_save_requires_readback_and_can_turn_off(self):
        fields = dict(self.SETTINGS, mode='off')
        response, _, persisted = self.pilot('POST', fields)
        self.assertEqual(response['status'], 200)
        self.assertEqual(response['payload']['settings'], fields)
        self.assertEqual(persisted, fields)
        response, _, _ = self.pilot('POST', fields, readback=False)
        self.assertEqual(response['status'], 503)


class SharedInferenceHandlerTests(unittest.TestCase):
    def setUp(self): self.handler = inference_handler.AitkInferenceHandler('driver', 'args')

    def request(self, **changes):
        value = {'method': 'GET', 'path_info': 'status', 'system_authtoken': 'fixture-system',
                 'session': {'user': 'fixture-user', 'authtoken': 'fixture-caller'}}
        value.update(changes)
        return self.handler.handle(json.dumps(value))

    def test_platform_session_and_system_auth_are_required(self):
        self.assertEqual(self.request(session={})['status'], 401)
        self.assertEqual(self.request(system_authtoken='')['status'], 503)

    def test_worker_and_caller_tokens_are_separated_and_never_returned(self):
        def check(caller, privileged, body):
            self.assertEqual(caller.token, 'fixture-caller')
            self.assertEqual(privileged.token, 'fixture-system')
            self.assertEqual(caller.request_timeout, 10)
            self.assertEqual(privileged.request_timeout, 10)
            self.assertEqual(body, {'action': 'status'})
            return {'available': False, 'connection': ''}
        with patch('aitk_inference.execute', side_effect=check): result = self.request()
        self.assertEqual(result['status'], 200)
        self.assertNotIn('fixture-system', json.dumps(result))
        self.assertNotIn('fixture-caller', json.dumps(result))
        self.assertEqual(result['headers']['Cache-Control'], 'no-store')

    def test_unknown_routes_and_native_exceptions_do_not_disclose_details(self):
        self.assertEqual(self.request(method='POST', path_info='search')['status'], 404)
        with patch('aitk_inference.execute', side_effect=RuntimeError('fixture-secret')):
            result = self.request()
        self.assertEqual(result['status'], 500)
        self.assertNotIn('fixture-secret', json.dumps(result))

    def test_each_entry_module_has_one_persistent_class_for_native_loader(self):
        import ast
        for module in (handler, inference_handler, private_handler):
            tree = ast.parse(Path(module.__file__).read_text())
            classes = [node for node in tree.body if isinstance(node, ast.ClassDef)
                       and any(isinstance(base, ast.Name) and base.id == 'PersistentServerConnectionApplication' for base in node.bases)]
            self.assertEqual(len(classes), 1)

    def test_inference_entry_bootstraps_app_modules_in_isolated_python(self):
        import subprocess
        program = '''import importlib.util,sys,types
splunk=types.ModuleType('splunk'); app=types.ModuleType('splunk.persistconn.application')
app.PersistentServerConnectionApplication=object
sys.modules.update({'splunk':splunk,'splunk.persistconn':types.ModuleType('splunk.persistconn'),'splunk.persistconn.application':app})
spec=importlib.util.spec_from_file_location('fixture_entry',sys.argv[1]); module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
assert hasattr(module,'AitkInferenceHandler')
'''
        result = subprocess.run([sys.executable, '-I', '-c', program, inference_handler.__file__], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_shared_transport_uses_caller_token_and_sanitizes_native_denial(self):
        runtime = handler.SearchService('fixture-user', 'fixture-caller')
        with patch.dict(sys.modules, {'splunk': splunk, 'splunk.rest': rest}), \
             patch.object(runtime, 'shared_aitk_status', return_value={'available': True, 'connection': 'approved'}), \
             patch.object(rest, 'simpleRequest', return_value=({'status': '403'}, '{"messages":[{"text":"fixture-private-error"}]}'), create=True) as call:
            with self.assertRaises(handler.ProviderError) as error: runtime.shared_aitk_complete('approved', 'Fixture')
        self.assertEqual(call.call_args.kwargs['sessionKey'], 'fixture-caller')
        self.assertNotIn('fixture-private-error', str(error.exception))
        self.assertEqual(error.exception.status, 403)

    def test_search_and_aitk_diagnostics_have_bounded_native_transport_timeouts(self):
        runtime = handler.SearchService('fixture-user', 'fixture-caller', request_timeout=10)
        with patch.dict(sys.modules, {'splunk': splunk, 'splunk.rest': rest}), patch.object(rest, 'simpleRequest', return_value=({}, '{}'), create=True) as call:
            runtime.request('/services/authentication/current-context')
            self.assertEqual(call.call_args.kwargs['timeout'], 10)
            runtime.aitk_job_log('/servicesNS/fixture-user/Splunk_ML_Toolkit/search/jobs/fixture_sid')
            self.assertEqual(call.call_args.kwargs['timeout'], 10)

    def test_metadata_query_parameters_are_sent_through_native_getargs(self):
        runtime = handler.SearchService('fixture-user', 'fixture-caller')
        with patch.dict(sys.modules, {'splunk': splunk, 'splunk.rest': rest}), patch.object(rest, 'simpleRequest', return_value=({}, '[]'), create=True) as call:
            self.assertEqual(runtime.request('/servicesNS/nobody/Splunk_ML_Toolkit/storage/collections/data/aitk_llm_connection?query=%7B%22name%22%3A%22Fixture%22%7D&limit=2&fields=name,provider,acl'), [])
            self.assertNotIn('?', call.call_args.args[0])
            self.assertEqual(call.call_args.kwargs['getargs']['query'], '{"name":"Fixture"}')
            self.assertEqual(call.call_args.kwargs['getargs']['fields'], 'name,provider,acl')
            self.assertEqual(call.call_args.kwargs['getargs']['limit'], '2')

    def test_204_is_pending_only_for_owned_preview_result_reads(self):
        runtime = handler.SearchService('fixture-user', 'fixture-caller')
        path = runtime.namespace + '/search/v2/jobs/123.4/results'
        with patch.dict(sys.modules, {'splunk': splunk, 'splunk.rest': rest}), patch.object(rest, 'simpleRequest', return_value=({'status':'204'}, b''), create=True) as call:
            self.assertEqual(runtime.request(path, 'POST', {'count':'201'}), {'resultsPending':True})
            self.assertEqual(call.call_count,1)
            for resource, method in ((path,'GET'), (path.rsplit('/',2)[0],'POST'), ('/services/server/info','GET')):
                with self.assertRaises(handler.ProviderError): runtime.request(resource,method)
        with patch.dict(sys.modules, {'splunk': splunk, 'splunk.rest': rest}), patch.object(rest, 'simpleRequest', return_value=({'status':'200'}, b''), create=True):
            with self.assertRaises(handler.ProviderError): runtime.request(path,'POST')


class CredentialIsolationTests(unittest.TestCase):
    def setUp(self):
        self.store = handler.CredentialStore('fixture-user', 'fixture-session')
        self.acl = {'owner': 'fixture-user', 'app': 'constellation', 'sharing': 'app',
                    'perms': {'read': [''], 'write': ['']}}

    def entry(self, acl=None, secret='{}'):
        return {'entry': [{'acl': self.acl if acl is None else acl,
                           'content': {'clear_password': secret}}]}

    def test_only_owner_app_and_empty_role_grants_are_accepted(self):
        for changes in ({'owner': 'other'}, {'app': 'other'}, {'sharing': 'global'},
                        {'sharing': 'user'}, {'perms': {}},
                        {'perms': {'read': ['*'], 'write': []}},
                        {'perms': {'read': [], 'write': ['admin']}},
                        {'perms': {'read': '', 'write': []}}):
            with self.subTest(changes=changes):
                acl = dict(self.acl, **changes)
                with patch.object(self.store, 'request', return_value=self.entry(acl)) as request:
                    with self.assertRaises(handler.ProviderError): self.store.read()
                    # The ACL endpoint is checked before requesting any secret.
                    self.assertEqual(request.call_args.args[0], self.store.entry + '/acl')
                    self.assertEqual(request.call_count, 1)

    def test_empty_lists_and_platform_empty_strings_are_supported(self):
        for roles in ([], ['']):
            acl = dict(self.acl, perms={'read': roles, 'write': roles})
            with patch.object(self.store, 'request', return_value=self.entry(acl)):
                self.assertEqual(self.store.read(), {})

    def test_new_ids_are_distinct_and_exact_user_scoped(self):
        other = handler.CredentialStore('other-user', 'other-session')
        self.assertNotEqual(self.store.name, other.name)
        self.assertTrue(self.store.entry.startswith('/servicesNS/fixture-user/constellation/storage/passwords/'))
        with patch.object(self.store, 'request', return_value=None) as request:
            self.assertIsNone(self.store.read())
        self.assertEqual([call.args[0] for call in request.call_args_list],
                         [self.store.entry + '/acl', self.store.legacy_entry + '/acl'])

    def test_legacy_record_of_another_owner_is_never_read(self):
        acl = dict(self.acl, owner='other')
        with patch.object(self.store, 'request', side_effect=[None, self.entry(acl)]) as request:
            self.assertIsNone(self.store.read())
        self.assertTrue(all(call.args[0].endswith('/acl') for call in request.call_args_list))

    def test_acl_is_rechecked_on_secret_read(self):
        changed = dict(self.acl, perms={'read': ['*'], 'write': []})
        with patch.object(self.store, 'request', side_effect=[self.entry(), self.entry(changed, 'invalid-json')]):
            with self.assertRaises(handler.ProviderError): self.store.read()

    def test_restricted_legacy_connection_is_updated_in_place(self):
        config = {'api_key': 'fixture-secret', 'model': 'fixture-model'}
        with patch.object(self.store, 'locate', return_value=self.store.legacy_entry), \
             patch.object(self.store, 'read', return_value=config), \
             patch.object(self.store, 'request') as request:
            self.store.write(config)
        self.assertEqual(request.call_args_list[0].args[0], self.store.legacy_entry)
        self.assertEqual(request.call_args_list[1].args,
                         (self.store.legacy_entry + '/acl', 'POST',
                          {'sharing': 'app', 'owner': 'fixture-user', 'perms.read': '', 'perms.write': ''}))
        self.assertEqual(request.call_count, 2)

    def test_new_connection_is_created_with_unique_id_and_verified(self):
        config = {'api_key': 'fixture-secret', 'model': ''}
        with patch.object(self.store, 'locate', return_value=None), \
             patch.object(self.store, 'read', return_value=config), \
             patch.object(self.store, 'request', return_value=self.entry()) as request:
            self.store.write(config)
        fields = request.call_args_list[0].args[2]
        self.assertEqual(fields['name'], self.store.name)
        self.assertEqual(fields['realm'], 'constellation.openai')
        self.assertEqual(fields['password'], '{}')
        self.assertEqual(request.call_args_list[1].args[0], self.store.entry + '/acl')
        self.assertEqual(request.call_args_list[2].args, (self.store.entry + '/acl',))
        self.assertEqual(json.loads(request.call_args_list[3].args[2]['password']), config)

    def test_new_connection_never_receives_secret_when_acl_restriction_fails(self):
        for result in (None, self.entry(dict(self.acl, owner='other'))):
            with self.subTest(result=result), patch.object(self.store, 'locate', return_value=None), \
                 patch.object(self.store, 'request', return_value=result) as request:
                with self.assertRaises(handler.ProviderError): self.store.write({'api_key': 'fixture-secret'})
                self.assertNotIn('fixture-secret', str(request.call_args_list))


if __name__ == '__main__': unittest.main()

class PreviewResultLimitTests(unittest.TestCase):
    def test_native_job_results_request_explicit_pagination(self):
        from test_preview_jobs import JobRuntime
        runtime=JobRuntime(rows=150)
        preview=runtime.preview({'query':'| makeresults count=150 | streamstats count AS row | table row'})
        self.assertEqual(len(preview['results']),150)
        results_call=next(call for call in runtime.calls if call[0].endswith('/results'))
        self.assertEqual(results_call[2]['count'],'201')
