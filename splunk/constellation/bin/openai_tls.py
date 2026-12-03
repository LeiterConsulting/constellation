"""Administrator-owned trust selection for the direct OpenAI worker."""
import os
from pathlib import Path
import ssl

from provider_service import OpenAIClient, ProviderError

POLICY_PATH = '/servicesNS/nobody/constellation/configs/conf-constellation_openai_tls/trust'
BUNDLE_PATH = 'etc/auth/constellation-openai-ca.pem'
MODES = ('default', 'managed')


def configured_mode(runtime):
    result = runtime.request(POLICY_PATH, optional=True)
    if result.get('unavailable') == 'not_available':
        return 'default'
    entries = result.get('entry') or []
    if len(entries) == 1:
        entry = entries[0]
        acl = entry.get('acl') or {}
        writers = (acl.get('perms') or {}).get('write')
        mode = entry.get('content', {}).get('mode')
        if (acl.get('app') == 'constellation' and acl.get('owner') == 'nobody'
                and acl.get('sharing') == 'app' and isinstance(writers, list)
                and set(writers) <= {'admin', ''} and mode in MODES):
            return mode
    raise ProviderError('OpenAI certificate trust settings could not be verified.', 503, 'provider_connection')


def trust_context(mode):
    if mode == 'default':
        return ssl.create_default_context()
    path = Path(os.environ['SPLUNK_HOME']) / BUNDLE_PATH
    try:
        context = ssl.create_default_context(cafile=str(path))
        certificates = context.cert_store_stats()
        if certificates['x509_ca'] and certificates['x509_ca'] == certificates['x509']:
            return context
    except (OSError, ValueError):
        pass
    raise ProviderError(
        'The managed OpenAI CA bundle could not be loaded. Check the PEM bundle on this search head.',
        503, 'provider_connection',
    )


def administration(caller, context, body, client=None):
    can_manage = 'admin' in context.get('roles', [])
    if not can_manage:
        if body is None:
            return {'canManage': False}
        raise ProviderError('Only Splunk administrators can manage OpenAI certificate trust.', 403)
    if body is None:
        try:
            return {'canManage': True, 'mode': configured_mode(caller)}
        except ProviderError:
            return {'canManage': True, 'unavailable': True}

    if set(body) != {'action', 'mode'} or body['action'] not in ('test', 'save') or body['mode'] not in MODES:
        raise ProviderError('Choose a valid OpenAI certificate trust option.')

    mode = body['mode']
    selected_context = trust_context(mode)
    if body['action'] == 'test':
        (client or OpenAIClient(selected_context)).test_connection()
        return {'message': 'OpenAI certificate verification passed.'}

    configured_mode(caller)
    caller.request(POLICY_PATH, 'POST', {'mode': mode})
    saved = configured_mode(caller)
    if saved != mode:
        raise ProviderError('The saved OpenAI certificate trust settings could not be verified.', 503,
                            'provider_connection')
    return {'canManage': True, 'mode': saved}
