import { useEffect, useState } from 'react';
import { providerRequest, type ProviderSettings } from './api';
import { Button, CollapsiblePanel, ControlGroup, Message, Select, Text } from './splunkUi';
import { Actions, Muted } from './styles';

const modes = {
  off: ['Off', 'Dashboard requests are refused.'],
  probe: ['Probe', 'Verify the caller’s identity without running searches or saving dashboards.'],
  fixture: ['Fixture', 'Create a preset count dashboard from one approved index.'],
  authoring: ['Authoring', 'Create dashboards using the caller’s approved connection and Splunk permissions.'],
} as const;

type Mode = keyof typeof modes;
type Fields = Record<'mode' | 'allowed_users' | 'allowed_index' | 'web_base' | 'authoring_provider'
  | 'authoring_route' | 'authoring_model' | 'authoring_receipt_limit', string>;
type FieldErrors = Partial<Record<keyof Fields, string>>;
type WebListener = { scheme: 'http' | 'https' | 'unknown'; port: number | null };
type Settings = { canManage: false } | { canManage: true; unavailable: true }
  | { canManage: true; user: string; settings: Fields; fieldErrors: FieldErrors; web: WebListener };
type EditableSettings = Extract<Settings, { settings: Fields }>;
type Connection = Pick<ProviderSettings, 'provider' | 'baseUrl' | 'model' | 'configured'>;

function browserBase(web: WebListener) {
  const url = new URL(window.location.href);
  const path = url.pathname.match(/^(\/(?:[A-Za-z0-9_-]+\/)*[a-z]{2}-[A-Z]{2})\/app\/constellation\//);
  if (!path) return '';
  if (url.protocol === 'https:') return url.origin + path[1];
  if (web.scheme !== 'https' || !web.port) return '';
  url.protocol = 'https:';
  url.port = String(web.port);
  return url.origin + path[1];
}

function loopback(value: string) {
  try {
    return /^(?:localhost\.?|127(?:\.\d+){3}|\[::1\])$/i.test(new URL(value).hostname);
  } catch {
    return false;
  }
}

export default function McpPilotSettings({ connection, disabled }: { connection: Connection | null; disabled: boolean }) {
  const [saved, setSaved] = useState<EditableSettings | 'unavailable' | null>(null);
  const [draft, setDraft] = useState<Fields | null>(null);
  const [errors, setErrors] = useState<FieldErrors>({});
  const [saving, setSaving] = useState(false);
  const [notice, setNotice] = useState<{ type: 'info' | 'error'; text: string } | null>(null);

  function read(settings: Settings) {
    if (!settings.canManage) return;
    if (!('settings' in settings)) {
      setSaved('unavailable');
      return;
    }
    setSaved(settings);
    setDraft(settings.settings);
    setErrors(settings.fieldErrors);
  }

  useEffect(() => {
    const controller = new AbortController();
    void providerRequest<Settings>('mcp_pilot_settings', undefined, controller.signal).then(settings => {
      if (!controller.signal.aborted) read(settings);
    }).catch(() => { /* Keep connection settings accessible if the admin check cannot be loaded. */ });
    return () => controller.abort();
  }, []);

  if (saved === null) return null;
  if (saved === 'unavailable' || !draft) return <CollapsiblePanel title="MCP dashboard pilot" appearance="subtle">
    <Message type="error">The pilot policy could not be read or its permissions could not be verified.</Message>
  </CollapsiblePanel>;

  const busy = disabled || saving;
  const authoring = draft.mode === 'authoring';
  const hasLinks = authoring || draft.mode === 'fixture';
  const suggestedBase = hasLinks ? browserBase(saved.web) : '';
  const selected = connection?.configured && connection.model && connection.baseUrl && connection.provider !== 'aitk'
    ? { authoring_provider: connection.provider, authoring_model: connection.model,
        authoring_route: connection.baseUrl.replace(/\/+$/, '') }
    : null;
  const current = saved.settings;
  const isAllowed = current.allowed_users.split(',').some(name => name.trim() === saved.user);
  const drift = current.mode === 'authoring' && isAllowed && connection
    && (!selected || selected.authoring_provider !== current.authoring_provider
      || selected.authoring_model !== current.authoring_model
      || selected.authoring_route !== current.authoring_route.replace(/\/+$/, ''));
  const savedMode = modes[current.mode as Mode]?.[0] ?? 'Unknown';

  function change(field: keyof Fields, value: string) {
    setDraft(previous => previous && { ...previous, [field]: value });
    setErrors(previous => ({ ...previous, [field]: undefined }));
    setNotice(null);
  }

  function useConnection() {
    if (!selected) return;
    setDraft(previous => previous && { ...previous, ...selected });
    setErrors(previous => ({ ...previous, authoring_provider: undefined, authoring_route: undefined, authoring_model: undefined }));
    setNotice(null);
  }

  async function save() {
    setSaving(true);
    setNotice(null);
    try {
      const result = await providerRequest<Settings>('mcp_pilot_settings', { settings: draft });
      if (!('settings' in result)) throw new Error('The pilot policy could not be confirmed.');
      read(result);
      setNotice({ type: 'info', text: 'Dashboard pilot settings saved.' });
    } catch (failure) {
      if (failure instanceof Error && 'fieldErrors' in failure) setErrors(failure.fieldErrors as FieldErrors);
      setNotice({ type: 'error', text: failure instanceof Error ? failure.message : 'The pilot policy could not be saved.' });
    } finally {
      setSaving(false);
    }
  }

  return <CollapsiblePanel title="MCP dashboard pilot" appearance="subtle">
    <Muted>Saved mode is {savedMode}. {modes[current.mode as Mode]?.[1]}</Muted>
    <ControlGroup label="Mode" error={errors.mode}>
      <Select value={draft.mode} disabled={busy} onChange={(_event, { value }) => change('mode', String(value))}>
        {Object.entries(modes).map(([value, [label]]) => <Select.Option key={value} value={value} label={label}/>)}
      </Select>
    </ControlGroup>
    {draft.mode !== current.mode && <Muted>{modes[draft.mode as Mode]?.[1]}</Muted>}
    <ControlGroup label="Allowed users" help="Comma-separated Splunk usernames. Leave this empty to grant no access." error={errors.allowed_users}>
      <Text value={draft.allowed_users} disabled={busy} onChange={(_event, { value }) => change('allowed_users', value)}/>
    </ControlGroup>
    {draft.mode === 'fixture' && <ControlGroup label="Fixture index" error={errors.allowed_index}>
      <Text value={draft.allowed_index} disabled={busy} onChange={(_event, { value }) => change('allowed_index', value)}/>
    </ControlGroup>}
    {hasLinks && <>
      <ControlGroup label="Splunk Web base URL" help="Use the HTTPS URL reachable from Discovery, including the locale." error={errors.web_base}>
        <Text value={draft.web_base} disabled={busy} onChange={(_event, { value }) => change('web_base', value)}/>
      </ControlGroup>
      {saved.web.scheme === 'http' && <Message type="warning">Splunk Web is serving HTTP on its local listener. Dashboard links require an HTTPS Splunk Web address or reverse proxy.</Message>}
      {saved.web.scheme === 'unknown' && <Muted>Splunk Web’s listener could not be verified. Check the HTTPS address from Discovery.</Muted>}
      {loopback(draft.web_base) && <Message type="warning">A localhost link opens on the device running Discovery or the browser. Use an HTTPS address that those clients can reach.</Message>}
      {suggestedBase && suggestedBase !== draft.web_base && <Actions>
        <Button disabled={busy} onClick={() => change('web_base', suggestedBase)}>Use this HTTPS address</Button>
        <Muted>{suggestedBase}</Muted>
      </Actions>}
    </>}
    {authoring && <>
      <Button disabled={busy || !selected} onClick={useConnection}>Use my current connection</Button>
      {!selected && <Muted>Save an OpenAI or Ollama connection with a model to fill these fields.</Muted>}
      <ControlGroup label="Approved provider" error={errors.authoring_provider}>
        <Select value={draft.authoring_provider} disabled={busy} onChange={(_event, { value }) => change('authoring_provider', String(value))}>
          <Select.Option value="openai" label="OpenAI"/>
          <Select.Option value="ollama" label="Ollama"/>
        </Select>
      </ControlGroup>
      <ControlGroup label="Approved route" error={errors.authoring_route}>
        <Text value={draft.authoring_route} disabled={busy} onChange={(_event, { value }) => change('authoring_route', value)}/>
      </ControlGroup>
      <ControlGroup label="Approved model" error={errors.authoring_model}>
        <Text value={draft.authoring_model} disabled={busy} onChange={(_event, { value }) => change('authoring_model', value)}/>
      </ControlGroup>
      <ControlGroup label="Receipts per author" help="The default is 12. Higher limits require one allowed user." error={errors.authoring_receipt_limit}>
        <Text value={draft.authoring_receipt_limit} disabled={busy} onChange={(_event, { value }) => change('authoring_receipt_limit', value)}/>
      </ControlGroup>
    </>}
    {drift && <Message type="warning">Your saved connection differs from the approved pilot connection. Update your selected provider or model, or review and save the pilot policy.</Message>}
    <Button appearance="primary" disabled={busy || Object.keys(current).every(key => current[key as keyof Fields] === draft[key as keyof Fields])}
      onClick={() => void save()}>Save pilot settings</Button>
    {saving && <Muted role="status">Saving dashboard pilot settings…</Muted>}
    {notice && <Message type={notice.type}><span role="status">{notice.text}</span></Message>}
  </CollapsiblePanel>;
}
