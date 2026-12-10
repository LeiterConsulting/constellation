"""Administrator-only access to the pilot policy through Splunk REST."""
from urllib.parse import urlsplit

from mcp_pilot_policy import DEFAULTS, read_fields, validate
from provider_service import ProviderError

POLICY_PATH = '/servicesNS/nobody/constellation/configs/conf-constellation_mcp_pilot/pilot'


class PilotSettingsError(ProviderError):
    def __init__(self, field_errors):
        super().__init__('Review the marked pilot settings.', 422, 'pilot_settings_invalid')
        self.field_errors = field_errors


def verified_fields(runtime):
    entries = runtime.request(POLICY_PATH).get('entry') or []
    if len(entries) == 1:
        entry = entries[0]
        acl = entry.get('acl') or {}
        permissions = acl.get('perms') or {}
        if (entry.get('name') == 'pilot' and acl.get('app') == 'constellation'
                and acl.get('owner') == 'nobody' and acl.get('sharing') == 'app'
                and all(admin_only(permissions.get(access)) for access in ('read', 'write'))):
            content = entry.get('content') or {}
            return {key: content.get(key, default) for key, default in DEFAULTS.items()}
    raise ProviderError('The pilot stanza’s administrator permissions could not be verified.',
                        503, 'pilot_settings_unavailable')


def admin_only(roles):
    return (isinstance(roles, list) and 'admin' in roles
            and all(role in ('admin', '') for role in roles))


def web_listener(runtime):
    try:
        entries = runtime.request('/services/server/settings', optional=True).get('entry') or []
        settings = entries[0].get('content') or {} if len(entries) == 1 else {}
    except ProviderError:
        settings = {}
    ssl = str(settings.get('enableSplunkWebSSL', '')).lower()
    scheme = 'https' if ssl in ('1', 'true') else 'http' if ssl in ('0', 'false') else 'unknown'
    port = str(settings.get('httpport', ''))
    return {'scheme': scheme, 'port': int(port) if port.isascii() and port.isdigit()
            and len(port) <= 5 and 0 < int(port) <= 65535 else None}


def public_fields(fields, errors):
    # Keep invalid manually entered URL credentials and query strings out of responses.
    result = fields.copy()
    for key in ('web_base', 'authoring_route'):
        value = fields[key]
        try:
            url = urlsplit(value)
            safe = url.username is None and url.password is None and '?' not in value and '#' not in value
        except ValueError:
            safe = False
        if not safe:
            result[key] = ''
            errors[key] = 'Enter a URL without credentials, query parameters, or a fragment.'
    return result


def administration(runtime, body=None):
    entries = runtime.request('/services/authentication/current-context').get('entry') or []
    context = entries[0].get('content', {}) if len(entries) == 1 else {}
    if context.get('username') != runtime.user or 'admin' not in context.get('roles', []):
        if body is None:
            return {'canManage': False}
        raise ProviderError('Only Splunk administrators can manage the dashboard pilot.', 403)

    try:
        verified_fields(runtime)
        current = read_fields()
    except ProviderError:
        if body is None:
            return {'canManage': True, 'unavailable': True}
        raise

    if body is not None:
        supplied = body.get('settings')
        if set(body) != {'settings'} or not isinstance(supplied, dict) or set(supplied) != set(DEFAULTS):
            raise ProviderError('Supply all dashboard pilot settings.')
        policy, errors = validate(supplied)
        if errors:
            raise PilotSettingsError(errors)
        proposed = {key: value.strip() for key, value in supplied.items()}
        if policy['web_base']:
            proposed['web_base'] = policy['web_base']
        if policy['mode'] == 'authoring':
            proposed['authoring_route'] = policy['provider_route'][1]
            proposed['authoring_receipt_limit'] = str(policy['author_limit'])
        public_fields(proposed, errors)
        if errors:
            raise PilotSettingsError(errors)
        runtime.request(POLICY_PATH, 'POST', proposed)
        persisted = verified_fields(runtime)
        current = read_fields()
        if persisted != proposed or current != proposed:
            raise ProviderError('The save could not be confirmed. Reopen Settings to check the effective policy.',
                                503, 'pilot_settings_unavailable')

    _, errors = validate(current)
    return {'canManage': True, 'user': runtime.user, 'settings': public_fields(current, errors),
            'fieldErrors': errors, 'web': web_listener(runtime)}
