"""Check create-only registration, retry behavior and the app reload boundary."""
from configparser import ConfigParser
import importlib
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import Mock, patch

APP = Path(__file__).resolve().parents[1] / 'splunk' / 'constellation'


def reply(status, payload=None):
    return SimpleNamespace(status=status), json.dumps(payload).encode()


class RegistrationTests(unittest.TestCase):
    def setUp(self):
        splunk = ModuleType('splunk')
        splunk.rest = ModuleType('splunk.rest')
        splunk.rest.simpleRequest = self.request = Mock()
        application = ModuleType('splunk.persistconn.application')
        application.PersistentServerConnectionApplication = type('Persistent', (), {})
        with patch.dict(sys.modules, {'splunk': splunk, 'splunk.rest': splunk.rest,
                                     'splunk.persistconn.application': application}), \
                patch.object(sys, 'path', [str(APP / 'bin'), *sys.path]):
            self.module = importlib.import_module('mcp_registration_handler')
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        directory = temporary.name
        manifest = Path(directory) / 'mcp_registration.json'
        self.tools = [
            {'name': 'constellation_create_dashboard'},
            {'name': 'constellation_get_creation_status'},
            {'name': 'constellation_inspect_dashboard_source'},
        ]
        manifest.write_text(json.dumps({'external_app_id': 'constellation', 'tools': self.tools}))
        manifest_patch = patch.object(self.module, 'MANIFEST', manifest)
        manifest_patch.start()
        self.addCleanup(manifest_patch.stop)

    def operations(self):
        return [(call.args[0], call.kwargs.get('method', 'GET'),
                 json.loads(call.kwargs['jsonargs']) if 'jsonargs' in call.kwargs else None)
                for call in self.request.call_args_list]

    def test_reload_and_rest_authority(self):
        settings = ConfigParser()
        settings.read(APP / 'default/app.conf')
        self.assertEqual(settings['triggers']['reload.constellation_mcp_registration'],
                         'http_post /constellation/mcp/registration')
        restmap = ConfigParser()
        restmap.read(APP / 'default/restmap.conf')
        route = restmap['script:constellation_mcp_registration']
        self.assertEqual(route['capability'], 'mcp_tool_admin')
        self.assertEqual(route['requireAuthentication'], 'true')
        self.assertEqual(route['passSession'], 'true')
        for prop in ('passSystemAuth', 'passPayload', 'passHttpHeaders', 'passHttpCookies'):
            self.assertEqual(route[prop], 'false')
        handler = self.module.RegistrationHandler()
        self.assertEqual(handler.handle('{"method":"GET"}')['status'], 405)
        self.assertEqual(handler.handle('{"method":"POST","system_authtoken":"ignored"}')['status'], 401)
        self.request.assert_not_called()

    def test_creates_only_missing_definitions_and_reuses_session(self):
        self.request.side_effect = [reply(200, {'tools': [self.tools[1]]}), reply(201), reply(201)]
        response = self.module.RegistrationHandler().handle(json.dumps({
            'method': 'POST', 'session': {'authtoken': 'installer-fixture'},
            'payload': '{"tools":[]}', 'query': [['external_app_id', 'another_app']],
        }))
        self.assertEqual(response, {'status': 200, 'payload': {'status': 'complete', 'registered': 2}})
        self.assertEqual(self.operations(), [('/services/mcp_tools', 'GET', None),
                                            ('/services/mcp_tools', 'POST', self.tools[0]),
                                            ('/services/mcp_tools', 'POST', self.tools[2])])
        self.assertEqual(self.request.call_args_list[0].kwargs['getargs']['external_app_id'], 'constellation')
        self.assertTrue(all(call.kwargs['sessionKey'] == 'installer-fixture'
                            for call in self.request.call_args_list))

    def test_missing_mcp_server_and_catalog_failure_do_not_write(self):
        for response in (reply(404), reply(403), reply(200, {'tools': {}})):
            with self.subTest(status=response[0].status):
                self.request.reset_mock()
                self.request.return_value = response
                self.assertEqual(self.module.register_missing('fixture'), {'status': 'deferred', 'registered': 0})
                self.request.assert_called_once()

    def test_retry_reads_back_after_an_uncertain_create(self):
        self.request.side_effect = [reply(200, {'tools': []}), reply(201), TimeoutError(),
                                    reply(200, {'tools': self.tools[:2]}), reply(201)]
        self.assertEqual(self.module.register_missing('fixture'), {'status': 'deferred', 'registered': 1})
        self.assertEqual(self.module.register_missing('fixture'), {'status': 'complete', 'registered': 1})
        self.assertEqual(self.operations()[-2:], [('/services/mcp_tools', 'GET', None),
                                                 ('/services/mcp_tools', 'POST', self.tools[-1])])

    def test_collision_only_counts_when_app_owns_the_name(self):
        for existing, outcome in ((self.tools, 'complete'), (self.tools[1:], 'deferred')):
            with self.subTest(outcome=outcome):
                self.request.reset_mock()
                self.request.side_effect = [reply(200, {'tools': self.tools[1:]}), reply(409),
                                            reply(200, {'tools': existing})]
                self.assertEqual(self.module.register_missing('fixture'), {'status': outcome, 'registered': 0})
                self.assertEqual([method for _, method, _ in self.operations()], ['GET', 'POST', 'GET'])
