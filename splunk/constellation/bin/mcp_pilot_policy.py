"""Read and validate the administrator-owned dashboard pilot policy."""
from configparser import ConfigParser, Error
from pathlib import Path
import re
from urllib.parse import urlsplit

from mcp_pilot_ledger import DEFAULT_AUTHOR_LIMIT, MAX_AUTHOR_LIMIT
from provider_service import ProviderError

INDEX_PATTERN = re.compile(r'[A-Za-z0-9_][A-Za-z0-9_.-]{0,119}')
MODES = ('off', 'probe', 'fixture', 'authoring')
OPENAI_ROUTE = 'https://api.openai.com/v1'
DEFAULTS = {
    'mode': 'off', 'allowed_users': '', 'allowed_index': '', 'web_base': '',
    'authoring_provider': '', 'authoring_route': '', 'authoring_model': '',
    'authoring_receipt_limit': str(DEFAULT_AUTHOR_LIMIT),
}


def configuration_error():
    return ProviderError('Ask an administrator to check the pilot configuration.', 503,
                         'pilot_configuration')


def read_fields(app_root=None):
    root = Path(app_root) if app_root else Path(__file__).resolve().parent.parent
    settings = ConfigParser(interpolation=None)
    try:
        settings.read([root / folder / 'constellation_mcp_pilot.conf' for folder in ('default', 'local')],
                      encoding='utf-8')
        return {key: settings.get('pilot', key, fallback=default) for key, default in DEFAULTS.items()}
    except (OSError, ValueError, Error):
        raise configuration_error() from None


def clean_text(value, maximum):
    return (isinstance(value, str) and len(value) <= maximum
            and all(ord(char) >= 32 and ord(char) != 127 and not 0xD800 <= ord(char) <= 0xDFFF
                    for char in value))


def parsed_origin(value, schemes):
    if not isinstance(value, str) or len(value) > 500 or not re.fullmatch(r'[!-~]+', value):
        raise ValueError()
    url = urlsplit(value)
    if (url.scheme not in schemes or not url.hostname or url.username is not None
            or url.password is not None or '?' in value or '#' in value or url.port == 0
            or not re.fullmatch(r'[A-Za-z0-9.\-\[\]:]+', url.netloc)):
        raise ValueError()
    return url


def web_base(value):
    try:
        url = parsed_origin(value, ('https',))
        if not re.fullmatch(r'/(?:[A-Za-z0-9_-]+/)*[a-z]{2}-[A-Z]{2}/?', url.path):
            raise ValueError()
    except ValueError:
        raise ProviderError('The pilot needs its configured HTTPS Splunk Web base and locale.',
                            503, 'pilot_configuration') from None
    return value.rstrip('/')


def provider_selection(provider, route, model):
    return provider, OPENAI_ROUTE if provider == 'openai' else route.rstrip('/'), model


def validate(fields):
    """Return the runtime policy and field errors. Only active modes require their fields."""
    errors = {}
    values = DEFAULTS.copy()
    for key in DEFAULTS:
        value = fields.get(key, DEFAULTS[key])
        if clean_text(value, 8192 if key == 'allowed_users' else 500):
            values[key] = value.strip()
        else:
            errors[key] = 'Use a single line within the field length limit.'
    mode = values['mode']
    if mode not in MODES:
        errors['mode'] = 'Choose Off, Probe, Fixture, or Authoring.'
    users = {user.strip() for user in values['allowed_users'].split(',') if user.strip()}
    if any(len(user) > 200 for user in users):
        errors['allowed_users'] = 'Enter comma-separated Splunk usernames of up to 200 characters each.'
    result = {'mode': mode, 'users': users, 'index': values['allowed_index'], 'web_base': ''}
    if mode == 'fixture' and not INDEX_PATTERN.fullmatch(values['allowed_index']):
        errors['allowed_index'] = 'Enter a literal Splunk index name.'
    if mode in ('fixture', 'authoring'):
        try:
            result['web_base'] = web_base(values['web_base'])
        except ProviderError:
            errors['web_base'] = 'Enter an HTTPS Splunk Web URL ending in a locale such as /en-US.'
    if mode == 'authoring':
        provider, route, model = (values[key] for key in ('authoring_provider', 'authoring_route', 'authoring_model'))
        if provider not in ('openai', 'ollama'):
            errors['authoring_provider'] = 'Choose OpenAI or Ollama.'
        elif provider == 'openai' and route != OPENAI_ROUTE:
            errors['authoring_route'] = 'Use https://api.openai.com/v1 for OpenAI.'
        elif provider == 'ollama':
            try:
                if parsed_origin(route, ('http', 'https')).path not in ('', '/'):
                    raise ValueError()
            except ValueError:
                errors['authoring_route'] = 'Enter the saved Ollama origin without a path or credentials.'
        if not re.fullmatch(r'[A-Za-z0-9_.:/-]{1,200}', model):
            errors['authoring_model'] = 'Enter the exact saved model ID.'
        limit_text = values['authoring_receipt_limit']
        limit = int(limit_text) if re.fullmatch(r'[0-9]{1,2}', limit_text) else 0
        if not DEFAULT_AUTHOR_LIMIT <= limit <= MAX_AUTHOR_LIMIT:
            errors['authoring_receipt_limit'] = f'Enter a limit from {DEFAULT_AUTHOR_LIMIT} to {MAX_AUTHOR_LIMIT}.'
        elif limit > DEFAULT_AUTHOR_LIMIT and len(users) != 1:
            errors['authoring_receipt_limit'] = 'A higher limit requires exactly one allowed user.'
        result['author_limit'] = limit
        result['provider_route'] = provider_selection(provider, route, model)
    return result, errors


def config(app_root=None):
    fields = read_fields(app_root)
    # Off must remain an immediate kill switch even if dormant settings are invalid.
    if fields['mode'] == 'off':
        return {'mode': 'off'}
    policy, errors = validate(fields)
    if errors:
        raise configuration_error()
    return policy
