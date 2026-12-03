import { useEffect, useState } from 'react';
import Button from '@splunk/react-ui/Button';
import CollapsiblePanel from '@splunk/react-ui/CollapsiblePanel';
import ControlGroup from '@splunk/react-ui/ControlGroup';
import Message from '@splunk/react-ui/Message';
import Select from '@splunk/react-ui/Select';
import { providerRequest } from './api';
import { Actions, Muted } from './styles';

type TrustMode = 'default' | 'managed';
type TrustSettings = { canManage: true; mode: TrustMode; unavailable?: false }
  | { canManage: true; unavailable: true }
  | { canManage: false };

interface Props {
  disabled: boolean;
  onSaved: () => void;
}

export default function OpenAITrustSettings({ disabled, onSaved }: Props) {
  const [saved, setSaved] = useState<TrustMode | 'unavailable' | null>(null);
  const [mode, setMode] = useState<TrustMode>('default');
  const [pending, setPending] = useState<'test' | 'save' | null>(null);
  const [notice, setNotice] = useState<{ type: 'error' | 'info'; text: string } | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    void providerRequest<TrustSettings>('openai_tls', undefined, controller.signal).then(settings => {
      if (settings.canManage && !controller.signal.aborted) {
        if (settings.unavailable) setSaved('unavailable');
        else {
          setSaved(settings.mode);
          setMode(settings.mode);
        }
      }
    }).catch(() => {
      // Leave author settings available if administrative controls cannot be loaded.
    });
    return () => controller.abort();
  }, []);

  if (saved === null) return null;
  if (saved === 'unavailable') return <CollapsiblePanel title="OpenAI certificate trust" appearance="subtle">
    <Message type="error">OpenAI certificate trust settings could not be verified. Check the Constellation trust policy and its permissions.</Message>
  </CollapsiblePanel>;
  const busy = disabled || pending !== null;

  async function run(action: 'test' | 'save') {
    setPending(action);
    setNotice(null);
    try {
      if (action === 'test') {
        const result = await providerRequest<{ message: string }>('openai_tls', { action, mode });
        setNotice({ type: 'info', text: result.message });
      } else {
        const settings = await providerRequest<TrustSettings>('openai_tls', { action, mode });
        if (!settings.canManage || settings.unavailable) throw new Error('OpenAI certificate trust settings could not be saved.');
        setSaved(settings.mode);
        setMode(settings.mode);
        setNotice({ type: 'info', text: 'OpenAI certificate trust settings saved.' });
        onSaved();
      }
    } catch (error) {
      setNotice({ type: 'error', text: error instanceof Error ? error.message : 'The OpenAI certificate trust request failed.' });
    } finally {
      setPending(null);
    }
  }

  return <CollapsiblePanel title="OpenAI certificate trust" appearance="subtle">
    <Muted>This setting applies to direct OpenAI connections for everyone on this search head.</Muted>
    <ControlGroup label="Certificate authorities">
      <Select value={mode} disabled={busy} onChange={(_event, { value }) => {
        if (value === 'default' || value === 'managed') {
          setMode(value);
          setNotice(null);
        }
      }}>
        <Select.Option value="default" label="Server defaults"/>
        <Select.Option value="managed" label="Managed CA bundle"/>
      </Select>
    </ControlGroup>
    {mode === 'managed' ? <Muted>Place the approved PEM bundle at <code>$SPLUNK_HOME/etc/auth/constellation-openai-ca.pem</code> on this search head.</Muted> : null}
    <Actions>
      <Button disabled={busy} onClick={() => void run('test')}>Test connection</Button>
      <Button disabled={busy || mode === saved} onClick={() => void run('save')}>Save trust settings</Button>
    </Actions>
    <Muted>Test connection uses a key-free request to api.openai.com.</Muted>
    {pending ? <Muted role="status">{pending === 'test' ? 'Testing certificate trust…' : 'Saving certificate trust…'}</Muted> : null}
    {notice ? <Message type={notice.type}><span role="status">{notice.text}</span></Message> : null}
  </CollapsiblePanel>;
}
