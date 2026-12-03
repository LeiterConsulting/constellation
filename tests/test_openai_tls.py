"""Keep OpenAI trust administration separate from credentials and author roles."""
import copy
import ssl
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch
from urllib.error import HTTPError, URLError

from test_openai_private import Caller, Privileged, CONFIG, REQUEST
from openai_private import execute
from openai_tls import BUNDLE_PATH, POLICY_PATH, administration, configured_mode, trust_context
from provider_service import OpenAIClient, ProviderError


def policy(mode='default', writers=None):
    return {'entry': [{'content': {'mode': mode}, 'acl': {
        'app': 'constellation', 'owner': 'nobody', 'sharing': 'app',
        'perms': {'write': ['admin'] if writers is None else writers},
    }}]}


class OpenAITLSTests(unittest.TestCase):
    def test_ordinary_author_cannot_reach_policy_or_use_the_probe(self):
        caller = Mock()
        client = Mock()
        self.assertEqual(administration(caller, {'roles': ['user']}, None, client),
                         {'canManage': False})
        for action in ('test', 'save'):
            with self.assertRaises(ProviderError) as error:
                administration(caller, {'roles': ['user']}, {'action': action, 'mode': 'managed'}, client)
            self.assertEqual(error.exception.status, 403)
        caller.request.assert_not_called()
        client.test_connection.assert_not_called()

    def test_administrator_can_test_then_save_mode_using_caller_authority(self):
        caller, client = Mock(), Mock()
        caller.request.side_effect = [policy(), policy('managed'), policy('managed')]
        admin = {'roles': ['admin']}
        with patch('openai_tls.trust_context', return_value=Mock()) as context:
            result = administration(caller, admin, {'action': 'test', 'mode': 'managed'}, client)
            self.assertIn('verification passed', result['message'])
            client.test_connection.assert_called_once_with()
            caller.request.assert_not_called()
            saved = administration(caller, admin, {'action': 'save', 'mode': 'managed'})
            self.assertEqual(saved, {'canManage': True, 'mode': 'managed'})
            self.assertEqual(caller.request.call_args_list[1].args, (POLICY_PATH, 'POST', {'mode': 'managed'}))
            self.assertTrue(all(call.args == ('managed',) for call in context.call_args_list))

    def test_invalid_settings_acl_and_failed_validation_cannot_write(self):
        caller = Mock()
        admin = {'roles': ['admin']}
        for document in (policy(writers=['user']), policy('unchecked'), {'unavailable': 'restricted'}):
            with self.subTest(document=document):
                caller.request.return_value = document
                with self.assertRaises(ProviderError):
                    configured_mode(caller)
        for body in ({'action': 'save', 'mode': 'unchecked'}, {'action': 'test', 'mode': 'managed', 'path': '/elsewhere'}):
            with self.assertRaises(ProviderError):
                administration(caller, admin, body)
        caller.reset_mock()
        with patch('openai_tls.trust_context', side_effect=ProviderError('Invalid bundle')):
            with self.assertRaises(ProviderError):
                administration(caller, admin, {'action': 'save', 'mode': 'managed'})
        caller.assert_not_called()

    def test_managed_context_uses_fixed_bundle_with_certificate_and_hostname_checks(self):
        with tempfile.TemporaryDirectory() as directory, patch.dict('os.environ', {'SPLUNK_HOME': directory}):
            with self.assertRaises(ProviderError):
                trust_context('managed')
            with patch('openai_tls.ssl.create_default_context', wraps=ssl.create_default_context) as context:
                with self.assertRaises(ProviderError):
                    trust_context('managed')
                context.assert_called_once_with(cafile=str(Path(directory) / BUNDLE_PATH))
        context = trust_context('default')
        self.assertTrue(context.check_hostname)
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)

    def test_normal_models_and_responses_use_the_verified_shared_trust(self):
        client, context = Mock(), Mock()
        with tempfile.TemporaryDirectory() as root, patch('openai_private.CredentialStore') as store, \
                patch('openai_private.configured_mode', return_value='managed') as mode, \
                patch('openai_private.trust_context', return_value=context) as build, \
                patch('openai_private.OpenAIClient', return_value=client) as client_factory:
            store.return_value.read.return_value = CONFIG
            privileged = Privileged()
            for action, body in [('models', None), ('responses', copy.deepcopy(REQUEST))]:
                with self.subTest(action=action):
                    execute(Caller(), privileged, action, body, slot_root=root)
                    self.assertEqual(client.call.call_args.args[:2], (CONFIG['api_key'], action))
            mode.assert_called_with(privileged)
            build.assert_called_with('managed')
            client_factory.assert_called_with(context)

    def test_probe_checks_exact_openai_resource_without_authorization(self):
        opener = Mock()
        opener.open.side_effect = HTTPError('https://api.openai.com/v1/models', 401, 'fixture', {}, None)
        with patch('provider_service.build_opener', return_value=opener):
            OpenAIClient().test_connection()
            request, = opener.open.call_args.args
            self.assertEqual(request.full_url, 'https://api.openai.com/v1/models')
            self.assertEqual(request.get_method(), 'GET')
            self.assertFalse(request.has_header('Authorization'))
            with self.assertRaises(ProviderError):
                OpenAIClient().call('fixture', 'models')
            opener.open.side_effect = URLError(ssl.SSLCertVerificationError('fixture-proxy-detail'))
            with self.assertRaises(ProviderError) as error:
                OpenAIClient().test_connection()
            self.assertEqual(error.exception.code, 'provider_connection')
            self.assertIn('could not verify the certificate', str(error.exception))
            self.assertNotIn('fixture-proxy-detail', str(error.exception))
