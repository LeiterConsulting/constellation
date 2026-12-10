# <picture><source media="(prefers-color-scheme: dark)" srcset="assets/branding/exports/mark-dark-48.png"><img src="assets/branding/exports/mark-light-48.png" width="36" alt=""></picture> Constellation

Create and edit **Splunk Dashboard Studio** dashboards through a conversation beside a live canvas. Choose data your Splunk account can search, refine a selected chart or input, and save a normal native Studio dashboard.

**Version 1.1.5** · [Download](https://github.com/LeiterConsulting/constellation/releases/tag/v1.1.5) · [User guide](docs/user-guide.md) · [Capabilities chart](#capabilities-by-version) · [Release evidence](docs/validation.md#115-build-76)

Version 1.1.5 updates the bundled HTML sanitizer to DOMPurify 3.5.1. The release checks covered the installed dashboard preview and Discovery creation, including opening both receipt links over HTTPS. [Security advisory](https://github.com/advisories/GHSA-hrxw-jjj6-2g2j) · [MCP setup](docs/integrations/mcp-dashboard-pilot.md) · [Documentation](docs/README.md)

## Start here

1. **Install:** have an administrator install the release archive using the [installation guide](docs/installation.md).
2. **Connect:** open **Settings**, configure OpenAI, Ollama or an approved AITK connection, and run **Test model**.
3. **Build:** choose **New dashboard**, inspect accessible Splunk data and describe the question. Select an element to refine it in chat.
4. **Keep and use:** wait for **Draft saved** to resume later. Choose **Save to Splunk** for a new private native dashboard.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/workspace-docked-dark.jpg">
  <img src="docs/images/workspace-docked-light.jpg" alt="Constellation workspace with a dashboard canvas on the left and a docked conversation on the right.">
</picture>

*Actual 1.0 interface in the local preview, using the built-in synthetic example. No model is connected. Provider calls, persistent drafts and native saves require the installed Splunk app. [Screenshot provenance](docs/screenshots.md).*

## What you can do

- Start with an empty canvas, import Studio JSON, or reopen a private draft and its conversation.
- Create pages, charts, tables, inputs and drilldowns; focus chat on a chart, input or page.
- Inspect fields and sample coverage while editing. Keep units, exclusions and requirements in the dashboard brief.
- Use docked or floating conversation, contextual follow-ons, progress updates and a Stop control.
- Attach an image or PDF when the configured route and exact model support it.
- Upload supported native artwork and move compatible dashboard assets, reports, CSV lookups and macros between instances.

Constellation runs inside Splunk. It does not require a separate agent service or vector database.

## Create dashboards from Splunk Discovery Tool

In a Discovery chat or report, browse data on the connected Splunk instance, review a dashboard plan and submit it through Splunk MCP Server. The result includes links to a private native Studio dashboard and a matching editable Constellation draft. Both belong to the Splunk user authenticated by Discovery's MCP connection. Constellation's workspace also works independently. [Splunk Discovery Tool repository](https://github.com/LeiterConsulting/splunk-discovery-tool)

| MCP tool | What it does |
| --- | --- |
| `constellation_inspect_dashboard_source` | Adds optional field names and sample coverage for the selected index or reviewed SPL search. |
| `constellation_create_dashboard` | Rechecks the reviewed source, validates generated searches and Studio bindings, and saves both private artifacts. |
| `constellation_get_creation_status` | Looks up the caller's request and recovers verified links after a delayed or interrupted response. |

A Splunk administrator opens **Settings → MCP dashboard pilot** to select the mode, approve an authoring connection, and allow specific Splunk users. The pilot defaults to Off. The installer registers missing tools when Splunk MCP Server is ready. New catalog entries start disabled, and the companion registration JSON is available for manual setup. Source coverage describes sampled output rows, and Create runs fresh checks against the current data. [Administrator runbook](docs/integrations/mcp-dashboard-pilot.md) · [Tool contract](docs/integrations/mcp-dashboard-contract.md)

## Downloads

| File | Purpose |
| --- | --- |
| [Installable app](https://github.com/LeiterConsulting/constellation/releases/download/v1.1.5/constellation-1.1.5.tar.gz) | Install or update through Splunk app management. |
| [App and documentation bundle](https://github.com/LeiterConsulting/constellation/releases/download/v1.1.5/constellation-1.1.5-handoff.zip) | The app, MCP registration file, illustrated guide, and administrator documentation. |
| [MCP registration JSON](https://github.com/LeiterConsulting/constellation/releases/download/v1.1.5/constellation-1.1.5-mcp-registration.json) | Register missing tools manually for the optional MCP pilot. |
| [User guide · Markdown](https://github.com/LeiterConsulting/constellation/releases/download/v1.1.5/constellation-1.1.5-user-guide.md) | Standalone guide text. The bundle includes its local images. |
| [User guide · PDF](https://github.com/LeiterConsulting/constellation/releases/download/v1.1.5/constellation-1.1.5-user-guide.pdf) | Illustrated guide for reading or printing. |
| [MIT license](https://github.com/LeiterConsulting/constellation/releases/download/v1.1.5/LICENSE) | First-party license accompanying the app and documentation. |
| [Dependency notices](https://github.com/LeiterConsulting/constellation/releases/download/v1.1.5/constellation-1.1.5-third-party-notices.zip) | Upstream notices, also embedded in the app and included in the handoff. |
| [SHA256SUMS](https://github.com/LeiterConsulting/constellation/releases/download/v1.1.5/SHA256SUMS) | Verify every release download. |

## Capabilities by version

The workspace runs on a single Linux Splunk Enterprise search head. Use the chart to see which versions you need for each workflow and how far each combination was tested.

| Constellation | Splunk Enterprise | Splunk MCP Server | Splunk Discovery Tool | Workflow and evidence |
| --- | --- | --- | --- | --- |
| **1.1.5** packaged preview and Discovery API | **10.4.4** (Docker) | **2.0.0** | **3.0.0** | The candidate rendered both sample pages. Discovery inspected synthetic SPL and created a private Studio dashboard and draft using Ollama. Status recovered the receipt, and both HTTPS links opened. [Release evidence](docs/validation.md#115-build-76) |
| **1.1.4** Discovery Chat pilot | **10.2.1** (Docker) | **2.2.0** | **3.0.0** | The release candidate preserved the pilot policy during upgrade. Discovery inspected a synthetic SPL source and created a private Studio dashboard and matching editable draft using OpenAI. Both artifacts rendered. The lab's HTTPS receipt URLs were unreachable. [Pilot evidence](docs/validation.md#114-build-75) |
| **1.1.x** workspace | **10.2.8** (Studio 1.23.12) or **10.4.4** (Studio 1.26.6) | Not required | Not required | Create and edit dashboards, preview searches, reopen drafts, and save native Studio copies with OpenAI, Ollama, or approved AITK. The cited workspace qualification used 1.0.2. [Workspace evidence](docs/validation.md#102--october-30-2026) |
| **1.1.3** packaged workspace | **10.4.4** (Docker) | Not required | Not required | Install through Splunk, open Settings and the sample dashboard, switch pages and themes, and dock and undock the conversation. [Browser evidence](docs/validation.md#113-build-74) |
| **1.1.2** OpenAI certificate trust | **10.2.1** and **10.4.4** (Docker) | Not required | Not required | Configure a managed CA and test certificate trust without an API key. Model discovery and the structured model test passed in the 10.2.1 browser session. [OpenAI evidence](docs/validation.md#112-build-73) |
| **1.1.1** automatic registration | **10.4.4** | **2.0.0** | Not used | A clean Docker install registered Create, Status, and Inspect with their expected argument mappings. All three started disabled. [Install evidence](docs/validation.md#111-build-72) |
| **1.1.1** upgrade | **10.6.1** (Docker image, patch 1) | **2.0.0** | Not used | Upgrade added missing tools and preserved existing entries and enabled states. A live MCP client listed and called Status with the pilot off. [Upgrade evidence](docs/validation.md#111-build-72) |
| **1.1.0** Discovery pilot | **10.4.4** | **1.2.1** | **[3.0.0](https://github.com/LeiterConsulting/splunk-discovery-tool/releases/tag/v3.0.0)** | Review a plan from Chat or a Report, inspect its source, create a private Studio dashboard and editable draft, and recover both links through Status. Full Chat and Report creation was exercised on preview.2 with Discovery v3. On 1.1.0, Discovery exercised Status and Inspect, and the saved dashboards were read back. Fresh installs use manual registration. [Pilot evidence](docs/validation.md#110-build-71) |

For Discovery authoring, enable the tools and configure the pilot, an approved provider, and the intended Splunk user. Use a trusted HTTPS Splunk Web address reachable from the browser that opens the receipt links. [Setup guide](docs/integrations/mcp-dashboard-pilot.md#install-and-test)

Previews run a guarded read-only search subset as the current user, within fixed time and result limits. Partial or stale snapshots are labelled. Native saved dashboards retain normal Splunk execution and permissions. See the [support contract](docs/studio-support.md) for native coverage and deployment limits.

See [supported features and limits](docs/studio-support.md), [security and data flow](SECURITY.md) and [release evidence](docs/validation.md). A small model test does not establish dashboard correctness.

## Find your next step

| You want to… | Read |
| --- | --- |
| Create, refine, reopen or publish a dashboard | [User guide](docs/user-guide.md) |
| Configure Splunk, providers or shared AITK | [Installation](docs/installation.md) · [Providers](docs/providers.md) · [AITK setup](docs/aitk-setup.md) |
| Understand sharing and portable files | [Assets and portability](docs/assets-and-portability.md) |
| Resolve a problem or report a bug | [Troubleshooting](docs/troubleshooting.md) · [Support and updates](docs/support-policy.md) |
| Build or contribute | [Development](docs/development.md) · [Architecture](docs/architecture.md) · [Contributing](CONTRIBUTING.md) |

## Licensing

Constellation's first-party code and documentation are licensed under the [MIT License](LICENSE), copyright 2026 Leiter Consulting. Third-party components retain their own licenses. The app embeds the MIT license and [dependency notices](third_party/README.md); keep them with redistributed copies. Splunk and provider names identify integrations and do not imply endorsement.
