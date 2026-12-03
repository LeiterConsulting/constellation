"""Register the packaged tools using Splunk's authenticated app reload session."""
import json
from pathlib import Path

import splunk.rest
from splunk.persistconn.application import PersistentServerConnectionApplication


CATALOG = '/services/mcp_tools'
APP = 'constellation'
MANIFEST = Path(__file__).resolve().parent / 'contracts' / 'mcp_registration.json'


def catalog_names(token):
    response, raw = splunk.rest.simpleRequest(
        CATALOG, sessionKey=token, getargs={'external_app_id': APP, 'output_mode': 'json'},
        rawResult=True, timeout=5,
    )
    if int(response.status) != 200:
        return None
    tools = json.loads(raw)['tools']
    if not isinstance(tools, list):
        raise ValueError('Invalid MCP catalog')
    return {tool['name'] for tool in tools}


def register_missing(token):
    count = 0
    try:
        existing = catalog_names(token)
        if existing is None:
            return {'status': 'deferred', 'registered': count}
        tools = json.loads(MANIFEST.read_text(encoding='utf-8'))['tools']
        for tool in tools:
            if tool['name'] in existing:
                continue
            response, _ = splunk.rest.simpleRequest(
                CATALOG, sessionKey=token, method='POST', jsonargs=json.dumps(tool).encode('utf-8'),
                getargs={'output_mode': 'json'}, rawResult=True, timeout=5,
            )
            if int(response.status) in (200, 201):
                count += 1
                continue
            # A concurrent install or another app's tool may hold the name.
            # Check our app's catalog before treating a conflict as completed.
            if int(response.status) != 409 or tool['name'] not in (catalog_names(token) or ()):
                return {'status': 'deferred', 'registered': count}
    except Exception:
        # The reload is optional for the workspace. A later retry reads the
        # catalog again, including any creations that committed before a timeout.
        return {'status': 'deferred', 'registered': count}
    return {'status': 'complete', 'registered': count}


class RegistrationHandler(PersistentServerConnectionApplication):
    def __init__(self, _command_line=None, _command_arg=None):
        super().__init__()

    def handle(self, raw):
        request = json.loads(raw)
        if request.get('method') != 'POST':
            return {'status': 405, 'payload': {'status': 'method_not_allowed'}}
        token = (request.get('session') or {}).get('authtoken')
        if not token:
            return {'status': 401, 'payload': {'status': 'authentication_required'}}
        # A deferred registration does not make Splunk restart the workspace.
        return {'status': 200, 'payload': register_missing(token)}
