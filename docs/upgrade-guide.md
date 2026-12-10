# Update and recover Constellation

This guide covers Constellation 1.x app updates. Check the qualified rollback paths before opening newer drafts in an earlier version.

## Before updating

1. Record the installed Constellation/Splunk/Studio/provider versions.
2. Retain the exact current installer and its checksum.
3. Back up owned drafts/conversations, native dashboards, administrator configuration and encrypted credential storage through the approved Splunk backup process. Preserve its ACLs and encryption context; never place credentials in a distributable package.
4. Wait for drafts to save and finish or stop active authoring.
5. Review the destination release's [support scope](support-policy.md) and [validation](validation.md).

Removing the app or its private configuration can remove drafts, pending attachments, history and Trash. An exported native dashboard or portable file is not a complete draft/conversation backup.

## Install the update

Use **Install app from file** in Splunk app management and deliberately select its update option. Follow the instance's restart indication, then refresh old workspace tabs.

Constellation 1.0 retains **draft schema 3** and **portable format 5**. No credential, draft, media or native-view migration runs for the qualified 0.43-to-1.0 path. Content-derived browser/handler names prevent stale assets and workers, but a version label alone does not prove the new runtime loaded.

Version 1.0.1 also retains schema 3 and portable format 5. Its optional save receipts are metadata beside the snapshot, not new conversation fields. Older records need no migration; receipts must match the stored revision and content before they are used. The 1.0.0-to-1.0.1 update was checked on both recorded Enterprise targets without a restart. Follow your own instance's restart indication and refresh old workspace tabs. The [1.0.1 qualification](validation.md#101--october-30-2026) is separate from the earlier 1.0 rollback cycle.

## Verify after updating

Version 1.0.2 also retains schema 3, portable format 5 and the existing credential permissions. Larger initial-board planning requires no stored-document migration. Existing definitions and conversations are preserved. The [1.0.2 qualification](validation.md#102--october-30-2026) records the update checks separately from 1.0.1.

Constellation 1.1.0 retains draft schema 3, portable format 5, and the pilot's v1 MCP routes. For an update from the preview, retain the existing caller-owned drafts, dashboards, receipt store, and pilot settings. Check the enabled catalog against the separate registration JSON after updating. Follow the [registration procedure](integrations/mcp-dashboard-pilot.md#register-the-mcp-tools) for any missing entry.

Constellation 1.1.1 adds missing MCP tools during app reload when Splunk MCP Server is ready. It keeps existing catalog entries and their enabled states. After an update, check the three entries under **Splunk MCP Server → Tools**. The [runbook](integrations/mcp-dashboard-pilot.md#register-the-mcp-tools) covers late MCP Server installation and registration retries.

Constellation 1.1.2 uses the worker’s existing trust settings by default for direct OpenAI. Administrators can provision and test a managed CA bundle on the search head. Saving the trust selection affects newly started direct OpenAI requests. The MCP v1 contract is unchanged. [OpenAI certificate trust](providers.md#openai-certificate-trust) · [1.1.2 verification](validation.md#112-build-73)

Constellation 1.1.3 ships a new Vite 8 browser bundle. Refresh existing workspace tabs after the upgrade so they load the new assets. Draft schema 3, portable format 5, and the MCP v1 contract remain compatible. [1.1.3 verification](validation.md#113-build-74)

Constellation 1.1.4 shows your existing MCP pilot policy in **Settings → MCP dashboard pilot** for Splunk administrators. Compare the saved mode, users, approved connection, Web address, and receipt limit after updating. Check the enabled MCP tools and open both links from a new receipt using the author's Splunk Web session. [1.1.4 verification](validation.md#114-build-75)

Constellation 1.1.5 updates the bundled HTML sanitizer. Refresh open workspace tabs after upgrading. Open a dashboard with more than one page and switch pages to confirm that the updated preview loads. [1.1.5 verification](validation.md#115-build-76)

The 1.1.0 release record identifies the exact final-package upgrade test. The preceding preview.2 upgrade also preserved MCP entries, pilot settings, receipts, and private artifacts. Chat and Report both created dashboards on that build. [Upgrade evidence](validation.md#110-build-71) · [Preview.2 walkthrough](validation.md#published-package-upgrade--november-23-2026)

As an intended ordinary author:

1. Reopen a draft and its conversation, brief, page/input state and pending files.
2. Inspect a selected source and refresh its bounded preview.
3. Make one focused edit and verify unrelated work remains.
4. Confirm provider settings and the selected connection still work.
5. Save a new private native copy and inspect it in Studio.

Do not use a passing administrator test as ordinary-user permission evidence.

## Rollback limits

The recorded app-update cycle was **0.43 → 1.0 → 0.43 → 1.0** on the two qualified single-head targets. Exact draft/history/conversation/pending-file/token/native/preference preservation passed. **0.43 was an unpublished qualification baseline, not a release download.** This does not qualify rollback to the published 0.34 archive, an arbitrary older version, a fresh server or SHC.

Use an administrator-approved recovery plan and retained compatible archive/backups. Do not install an older writer against newer records unless that exact schema path is qualified. Schema-2 writers are not compatible rollback targets for schema-3 drafts; future-schema snapshots are rejected rather than rewritten.

Restore through normal Splunk administration, inspect uncertain writes before repeating them and never replay inference as part of recovery. Trash/version history help with app-level mistakes but do not replace platform backups.

## Maintainer changes

Keep provider adapters, compatibility rules, query guards, native editing and draft migrations modular. Schema changes need explicit sequential migrations, unknown-property preservation, future-version refusal and qualified rollback instructions. Changes to authority or vendor resolution require renewed security checks.

See [architecture](architecture.md), [development](development.md) and the preserved [versioned upgrade contracts](reference/upgrade-contracts.md) for detailed module-level invariants.

**Next:** [Installation](installation.md) · [Troubleshooting](troubleshooting.md) · [Release evidence](validation.md)
