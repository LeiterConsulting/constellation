# Release evidence

The current release is **Constellation 1.1.5 / build 76**. The workspace support profile and the opt-in MCP pilot have separate evidence. Earlier records preserve the original runtime, observed failures, and upgrade and rollback evidence. Private hosts, keys, indexed rows, user files, and lab screenshots remain outside Git.

## 1.1.5 build 76

The packaged browser bundle uses DOMPurify 3.5.1. The production dependency audit reported zero known vulnerabilities at release time. [DOMPurify advisory](https://github.com/advisories/GHSA-hrxw-jjj6-2g2j)

| Check | Recorded result |
| --- | --- |
| Installer | SHA-256 `68cd81d2466315007cb5ef80c0d39b5cb07ab19f7225d5afc49b00157096ef5e`. One app root and 564 regular files with no macOS metadata, extended tar headers, or local configuration. |
| Package comparison | Compared with the live-tested candidate (SHA-256 `5dcaaa812c645f5eedb35de34f81b8fb7a7bba53e10a12a741af52be979b9a5c`), only `default/app.conf` changed to identify version 1.1.5 and build 76. The MCP registration JSON matches 1.1.4. |
| Offline checks | 713 Python tests, 153 frontend tests, the production build, and the browser-load budget passed. The Studio renderer remained deferred. |
| Local AppInspect 4.4.0 precert | Zero errors, failures, or future failures, with eight warning checks and one skipped check. |
| Installed preview | The candidate upgraded 1.1.4 on disposable Splunk Enterprise 10.4.4. Seven installed browser assets matched the archive, including DOMPurify. Chromium rendered both sample pages, switched themes, and floated and docked the conversation. |
| Discovery creation | The Discovery Tool 3.0.0 API used a reviewed synthetic SPL plan, Splunk MCP Server 2.0.0, and live Ollama inference. Inspect returned 12 complete rows. Create saved a private Studio dashboard and draft, and Status returned the same receipt. Both original HTTPS URLs opened and rendered 12 requests and 3 errors. The editor restored the conversation. |

The Discovery API test used an isolated administrator connection and reviewed plan. The browser checks exercised the installed preview and both receipt destinations. AppInspect ran locally in precert mode.

## 1.1.4 build 75

Splunk administrators can review and save the MCP dashboard pilot policy in Settings. The default remains Off. The MCP v1 tool definitions and registration JSON are unchanged.

| Check | Recorded result |
| --- | --- |
| Installer | SHA-256 `36b7fc2c224b0075b26c013cda683860d15f7ab8ebbe62d7754407e311d6f570`. One app root and 564 regular files without macOS metadata or local configuration. |
| Package comparison | Compared with the development package installed in the labs, only `default/app.conf` changed to identify version 1.1.4 and build 75. The standalone MCP registration JSON matches the previous release. |
| Offline checks | 713 Python tests, 153 frontend tests, the production build, and the browser-load budget passed. The Studio renderer remained deferred. |
| Local AppInspect 4.4.0 precert | Zero errors, failures, or future failures, with eight warning checks and one skipped check. |
| Administrator policy | On a disposable Enterprise 10.4.4 installation, upgrading from 1.1.3 kept the manual local policy. Settings showed the existing values, rejected invalid fields, and saved policy changes. An ordinary user saw no administrative controls and received HTTP 403 on a direct save. Discovery Status reflected the changed mode on its next request. |
| Discovery Chat authoring | On Enterprise 10.2.1 in Docker with MCP Server 2.2.0 and Discovery Tool 3.0.0, the upgrade preserved the existing policy and its admin-only ACL. Discovery inspected 12 synthetic rows and created a private Studio dashboard and editable draft using the existing OpenAI connection. Both rendered 12 requests and three errors, and the editor restored the conversation. |
| Receipt link reachability | The 10.2.1 lab's receipt URL used a loopback HTTPS address. The browser could reach that lab's Splunk Web listener over HTTP. Both exact receipt links failed to connect, and the two saved artifacts were opened directly on the existing listener. |

The Discovery creation test used the existing administrator connection. Other author roles, report creation, and HTTPS link reachability were outside the passing scope of this walkthrough. AppInspect ran locally in precert mode.

## 1.1.3 build 74

The production browser bundle uses Vite 8.3.8 with the previous compilation targets. The migration normalizes Splunk’s CommonJS component exports and keeps Lodash compatible with the RequireJS loader on Splunk Web. This patch updates the Splunk UI and development dependencies and retains the MCP v1 registration definitions.


| Check | Recorded result |
| --- | --- |
| Installer | SHA-256 `4ff7df79e0193b74dfb803d895bbc86f99798c510258db3328f5ce37b7218e81`. One app root and 561 regular files with no macOS metadata, local configuration, or certificate bundles. |
| Package comparison | Compared with the browser-qualified Vite 8 candidate, only `default/app.conf` changed to identify version 1.1.3 and build 74. The separate MCP registration JSON retains SHA-256 `9b796a6721f26ddd7c7dd1dc39b6a1a23af82b042da1cf636ddbe2592e12597a`. |
| Local validation | 709 Python tests, 153 frontend tests, the production build, and the browser-load budget passed. The initial JavaScript measured 1,615,841 bytes raw and 461,110 bytes gzip. The Studio renderer remained deferred. |
| Local AppInspect 4.4.0 precert | Zero errors, failures, or future failures, with eight warning checks and one skipped check. |
| Docker upgrade and browser | The exact 1.1.3 archive upgraded the published 1.1.2 release on Enterprise 10.4.4. Six installed browser assets matched the archive. Chromium opened the workspace and Settings, rendered both sample pages, switched themes, returned keyboard focus, floated and docked the conversation, and opened a blank dashboard. |

The signed-in browser check used the bundled synthetic dashboard and a disposable Splunk administrator. Earlier sections record provider, native authoring, and Discovery qualification. AppInspect ran locally in precert mode.

## 1.1.2 build 73

This release adds search-head trust settings for direct OpenAI. Server defaults retain the worker’s configured certificate trust. A Splunk administrator can select a fixed host-managed PEM bundle and test it without a provider key. Both modes verify the certificate and hostname. The MCP v1 tools and registration definitions are unchanged.

| Check | Recorded result |
| --- | --- |
| Installer | SHA-256 `e037a74a2f536199e1f139dadea4ba0f7bc8e9d6270f152913a6faf9c1d2a03c`. One app root and 562 regular files with no macOS metadata, local configuration, or certificate bundles. |
| Local validation | 709 Python tests, including a Python 3.9 run, 151 frontend tests, the production build, and the browser-load budget passed. |
| Local AppInspect 4.4.0 precert | Zero errors, failures, or future failures, with eight warning checks and one skipped check. |
| Docker upgrade and access | An Enterprise 10.4.4 upgrade from 1.1.1 verified administrator-only trust tests and changes, rejection of missing and invalid bundles, and a return to server defaults. The ordinary-author probe reached provider authentication using a synthetic invalid key. |
| Signed-in browser | On Enterprise 10.2.1 in Docker with an approved CA for outbound HTTPS inspection, the saved managed bundle passed the key-free connection test. Model discovery and the structured model test passed with the saved OpenAI connection. |

These checks cover trust, provider access and upgrade behavior. The earlier records below describe dashboard authoring and Discovery qualification. The AppInspect result is from local precert. [Administrator setup](providers.md#openai-certificate-trust)

## 1.1.1 build 72

This release adds install-time registration on a single Enterprise search head. The packaged tool names, arguments, route mappings and pilot default are the same as in 1.1.0.

| Check | Recorded result |
| --- | --- |
| Installer | SHA-256 `12fce26a9836b81025e0e8509b21a512ca39926fbaab0af07bed23866bf63782`. One app root and 560 regular files, with no macOS metadata or local configuration. |
| Root cause | The native declaration probe passed the MCP signature check. AppInspect 4.4.0's general static-directory allowlist rejected the signature JSON. The Enterprise 10.6.1 Docker probe (patch 1) with both declarations also left the catalog empty after installation. |
| Clean install | Enterprise 10.4.4 Docker with MCP Server 2.0.0. The app install registered all three previously absent definitions before any restart. All three started disabled, and the argument contracts and execution mappings matched the packaged definitions. |
| Upgrade | Enterprise 10.6.1 Docker (patch 1) with MCP Server 2.0.0. Upgrade from 1.1.0 filled two missing entries and preserved an existing enabled entry with a custom title, plus a separate app's entry. |
| Retry and access | An MCP administrator retry created zero entries on both instances. An ordinary Splunk user received HTTP 403. An MCP client listed the previously enabled Status tool and received `feature_disabled` when calling it with the pilot off. |
| Local validation | 702 Python tests, including a Python 3.9 run, 151 frontend tests, and the production build passed. AppInspect 4.4.0 precert reported zero errors, failures, or future failures, eight warning checks, and one skipped check. |

These tests used disposable Docker instances. The install path uses Splunk's documented app reload trigger and MCP catalog API. The full Discovery Chat and Report creation walkthrough used preview.2. The 1.1.1 package was checked for registration and Status. Independent acceptance and Cloud certification are outside this record.

## 1.1.0 build 71

This release carries the workspace and opt-in MCP pilot qualified in preview.2. The pilot continues to default to off. The [preview.2 walkthrough](#110-preview2-build-70) records the full Discovery Chat and Report creation runs, and the [1.0.2 record](#102--october-30-2026) preserves the earlier multi-provider workspace evidence.

| Check | Recorded result |
| --- | --- |
| Installer | SHA-256 `d513a601baedf0358b5d3628ac3c220bf442c1ba12ac53e368c136c0fb1b7055`. The archive contains 557 regular files. |
| Runtime comparison | The only changed archive member from preview.2 is `default/app.conf`, which identifies version 1.1.0 and build 71. The separate MCP registration JSON is byte-identical with SHA-256 `9b796a6721f26ddd7c7dd1dc39b6a1a23af82b042da1cf636ddbe2592e12597a`. |
| Offline checks | 697 Python tests, 151 frontend tests, and the production build passed. |
| Local AppInspect 4.4.0 precert | Zero errors, failures, or future failures, with eight warning checks and one skipped check. |
| Live upgrade | The verified final archive upgraded build 70 on Enterprise 10.4.4 with MCP Server 1.2.1. No restart was required. All 17 registration definitions and their enablement, pilot and provider settings, caller roles, 18 retained receipts, 24 private draft records, and 23 private native views matched. |
| Post-upgrade readback | Status and source inspection responded as the existing caller. The two synthetic Discovery Studio/draft pairs matched and all eight saved searches reran with the reviewed source. Both dashboards retained the expected counts of 12 requests and three failures. |

This exact-archive check used the existing pilot identity. Distinct-user live acceptance, production rollout, search-head clustering, and Cloud certification require separate qualification.

## 1.0.2 — October 30, 2026

The qualified app bytes are retained unchanged for the 1.0.2 release. The same archive was installed on the two existing single-head Enterprise targets without a restart.

| Item | Recorded result |
| --- | --- |
| Package | 1.0.2 / build 62; SHA-256 `7df2620bb442ac4617f46cae677c29af1719d99984e5cddb010eb461288958fc` |
| Release | [v1.0.2](https://github.com/LeiterConsulting/constellation/releases/tag/v1.0.2) |
| Archive | 550 regular files / 5,596,190 bytes; one app root; no macOS sidecars, extended tar metadata or local evidence |
| Offline checks | 672 Python / 151 frontend tests passed; Node 22 production build and browser budget passed |
| AppInspect 4.2.1 precert | 0 errors / 0 failures / 0 future failures; 7 warning checks / 1 skipped; local precert, not Cloud certification |
| Larger ordinary-author cohort | Three fresh eight-page, 24-chart create/edit cycles per provider; all nine cycles and 27 turns passed on Enterprise 10.2.8 |
| Editing and persistence | Named min/max table additions, selected line-to-area conversion, unrelated-definition preservation, row/detail/return routing, exact conversation/draft reopen and private native save/readback |
| Ordinary-user browser | All three providers: element selection, focused chat title edit, row/detail/return navigation and refresh. Exact readback preserved unrelated native work. AITK also saved through the app dialog and opened the populated native table |
| Native graph bindings | Enterprise 10.4.4 ordinary-author creation/editing of three pages / nine network, Sankey and table charts using three shared sources; exact private save/reopen |
| Native rendering tier | All three graph-board pages rendered in native Studio using a separate administrator-owned private copy. This rendering tier is separate from the ordinary-author API/search/save evidence |
| Calculations | All nine boards exercised with actual bounded previews and separately labelled synthetic cutoff/missing-data probes; exact 150 retained, higher temperatures excluded, independent Wi-Fi and event populations retained |
| Cancellation and version gates | Stop during Ollama's second planning call returned cancellation, without a partial draft or delivered reply. All three providers rejected the unavailable native network family on the older target before inference |
| Preservation and cleanup | Existing hero definition/conversation/native view, administrator connections, AITK policy and author role unchanged. Four temporary users, two copied owner-only key records, one temporary role and all owned test views/configurations/jobs removed; key absence verified |

The ordinary-author accounts had no administrator, credential-store or vendor AI configuration/command capabilities. Direct OpenAI used `gpt-6-luna`, Ollama used `qwen3-coder:latest`, and managed AITK used the lab's approved OpenAI connection. The repeated cohort used one real sensor dataset; a separate component/severity log dataset exercised native network bindings. It is not a cross-model or business-domain success-rate benchmark.

| Provider | Creation times, three runs | Repairs across nine cohort turns |
| --- | --- | --- |
| OpenAI | 35.63 / 69.32 / 37.61 seconds | One creation repair for an invalid compose ID |
| Ollama | 109.42 / 78.33 / 78.04 seconds | None; two intentional internal planning calls per creation |
| Managed AITK | 73.24 / 71.28 / 86.94 seconds | None; two intentional internal planning calls per creation |

These are observed wall times including caller-scoped inspection and validation, not a latency guarantee or controlled speed comparison. Eligible named table edits took 3.48–3.70 seconds with no inference; OpenAI's more complex pipelines retained model editing. Existing recovery limits remained three model calls, sixteen query checks and the elapsed-time admission budget. Native alias probes separately verified shared stats/timechart aliases under all four temporary accounts.

The calculation checks covered 58 generated source definitions: 49 actual previews completed, and nine raw-detail previews remained explicitly partial at the row bound. Synthetic probes checked known values and populations separately. Neither bounded data inspection nor synthetic agreement proves every analytical decision is correct.

Preparatory candidates exposed native target-only graph-node membership, invalid internal field names, repeated timechart specifiers with different aliases, redundant source fragments, overly large focused-repair context and omitted exact table aliases/projections. Fixes retain caller searches and native validation. A preparatory save conflict came from the test browser autosaving a draft while the API harness was writing it; conflict protection held and the harness was corrected. The cancellation probe initially expected the wrong result response; it was corrected to the existing HTTP 409 cancellation contract, without a runtime change. Superseded archives and private evidence remain local.

The initial planner remains bounded to eligible empty inspected SPL canvases. Complex pipelines, native table-sparkline formatting and unsupported combinations retain general authoring. Existing drafts and graphs are preserved during installation rather than automatically rewritten. Full native parity, arbitrary providers/models, unaided-user acceptance, production performance, SHC and Cloud approval remain outside this qualification.

## 1.0.1 — October 30, 2026

The qualified candidate bytes are retained for the 1.0.1 release. These patch checks supplement the earlier 1.0.0 qualification below.

| Item | Recorded result |
| --- | --- |
| Package | 1.0.1 / build 61; SHA-256 `8f875e0a204630589df32c1bec8b8d4e6e4d50d49fd01b6951c38617b4b79515` |
| Archive | 545 regular files / 5,574,733 bytes; one app root; no macOS sidecars or extended tar metadata |
| Release | [v1.0.1](https://github.com/LeiterConsulting/constellation/releases/tag/v1.0.1) |
| Installation | Same archive on Enterprise 10.2.8 and 10.4.4; no restart required |
| Offline checks | 637 Python / 151 frontend tests passed; Node 22 production build and browser budget passed |
| AppInspect 4.2.1 precert | 0 errors / 0 failures / 0 future failures; 7 warning checks / 1 skipped |
| Repeated ordinary-author flows | Three two-page creation/edit cycles per provider: OpenAI, Ollama and managed AITK; all nine completed with exact draft reopen and private native definition readback |
| Recovery | One OpenAI creation used the existing bounded repair loop; the other seventeen cohort turns completed without repair. Temperature-cutoff and independent-measurement probes passed separately |
| Page scheduling | An existing eight-page, 65-tile, 32-source operational dashboard reached later-page sources, including graph auxiliary sources and dynamic inputs; original definitions and conversation remained unchanged |
| Browser flows | All three providers: selected-table chat edits, live preview rows and overview/detail/return navigation; normal Studio rendering and row/return checks. An edited AITK draft also passed the app’s save-private-copy dialog and exact native readback |
| Save diagnosis | A controlled response disconnect was confirmed by exact readback/receipt. A real stale-browser conflict retained the winning revision; the existing save-as-new action preserved the browser's work |

The cohort used direct OpenAI **gpt-6-luna**, Ollama **qwen3-coder:latest** and the existing managed AITK connection. Creation took approximately 28–46 seconds for direct OpenAI, 14–28 seconds for Ollama and 26–30 seconds for AITK in this small concurrent lab exercise. These are observed samples, not a latency guarantee or comparison of equivalent models/hardware. Ordinary authors had no native credential-store capabilities.

The preview retains 200-row/five-second query limits and an eight-consumer-source bound **per active page**. Capped operational and detail results remained partial. Page switching was exercised in the browser; late-result exclusion, effective-token caching, expiry and input/error distinctions also have offline regression coverage.

The recent-pointer failure is a reproduced post-commit failure path, not a confirmed explanation for every earlier save conflict. Its fix keeps an already verified primary save successful. True concurrent edits still require preserving both versions. The patch does not change native document schema, query/measurement validation, draft schema 3, portable format 5 or credential permissions. Temporary authors, the copied provider key and private test objects were removed; existing administrator settings and the operational demo were preserved.

The AppInspect warnings cover bundled Splunk library telemetry, Python compatibility notices, admin-only Cloud role differences and a vendor schema's example IP string. They do not establish Cloud approval. This remains bounded single-search-head Enterprise qualification, without a new independent review, SHC coordination or complete Studio parity claim.

## 1.0.0 — October 29, 2026

### Qualified package

| Item | Recorded value |
| --- | --- |
| App | 1.0.0 / build 60 |
| SHA-256 | d53d62e3ce929a5a912cd1d6dccddaecbdee96d65a35d7b4a4a7f44cb0ddebc7 |
| Archive | 497 regular files / 5,548,484 bytes; one app root |
| Target A | Enterprise 10.2.8 / Studio 1.23.12 |
| Target B | Enterprise 10.4.4 / Studio 1.26.6 |
| Deployment | Single Linux Enterprise search head |
| Release | [v1.0.0](https://github.com/LeiterConsulting/constellation/releases/tag/v1.0.0) |

The release app bytes were not rebuilt for the documentation refresh. Documentation images are [synthetic local UI captures](screenshots.md), separate from qualification.

### What was checked

| Evidence | Result | What it establishes |
| --- | --- | --- |
| Offline suites at runtime qualification | 620 Python / 143 frontend tests; TypeScript and Node 22 build passed | Authored fixture and implementation regression checks |
| Release-source CI | Python 3.9/3.13, frontend/package and secret-scan passed on [release commit](https://github.com/LeiterConsulting/constellation/commit/f46530ab59f6ed03db2d36076b66c450b593059e) | Exact source publication gates; not live integration |
| AppInspect precert | 0 errors / 0 failures / 0 future failures; 7 warnings / 1 skipped | Local precert results; not Cloud certification |
| Three-provider core | 15 completed model turns across ordinary authors, one call per turn | Selected multi-page creation, sparkline/element edits and report-context preservation |
| Additional operational datasets | Six creation/edit flows / twelve turns; controlled response-loss recovery | Selected actual-data queries, partial labels and no-replay delivery recovery |
| Second-target AITK 6.1 | Two-page application-data creation, table/return edits and browser chat/reopen passed | A protected configured connection worked without ordinary credential access |
| Native output | Rendering, input changes, row/detail/return navigation and private readback passed | Specific native cases on recorded versions; not all Studio options |
| Management and sharing | Native CRUD/XML restore, draft CRUD, authorized viewer access and shared-edit refusal passed | Selected ordinary-user and native ACL behavior |
| Cancellation/recovery | All three providers passed model-stage Stop with no late applied result | Cooperative app cancellation, not guaranteed upstream termination |
| Upgrade/rollback | 0.43 → 1.0 → 0.43 → 1.0 on both targets | Exact recorded draft/history/conversation/pending-file/token/native/preference preservation |
| Packaging/privacy | Archive and Gitleaks/publication checks passed; test users/keys/objects cleaned up | Reviewed artifact hygiene and bounded cleanup, not proof of no possible vulnerability |

The direct models were OpenAI **gpt-6-luna** and Ollama **qwen3-coder:latest**. AITK 6.1/6.2 used **OpenAI gpt-5-mini**, with a recorded **16,000-token / LOW** configuration. Connection tests and authoring qualification are separate; other models are not automatically covered.

### Interpretation and retained failures

Capped live previews in the operational-data cohort remained labelled **partial**. Tiny synthetic transformation probes separately checked missing-value/count/temperature rules. Neither result proves every business calculation is correct.

The detailed record preserves preparatory harness errors, superseded candidates and AITK 6.1 vendor update/delete HTTP 500s. The uncertain vendor mutation was not blindly replayed; its exact temporary record/credential were verified and removed under administrator authority. Existing user work and protected primary configuration were preserved.

Human/independent reviews remain follow-up work. No unaided-user success rate, independent human security audit, full native parity, production SLA, SHC coordination or Cloud approval is claimed.

### 1.0.0 technical release candidate — October 29, 2026

This heading preserves the original qualification link. Read the [complete dated 1.0 record](reference/validation-1.0.md#100-technical-release-candidate--october-29-2026). The accepted candidate bytes were published unchanged.

## 1.1.0-preview.2 build 70

The installable archive has SHA-256 `5fb8dfe4bd1aa82157abf46f2f676263a2492cbcef2802f7ace005f60f728dc0` and contains 557 regular files. The companion registration JSON has SHA-256 `9b796a6721f26ddd7c7dd1dc39b6a1a23af82b042da1cf636ddbe2592e12597a`. This package passed 697 Python tests, 151 frontend tests, and the production build. Local AppInspect 4.4.0 precert returned zero errors, failures, or future failures, with eight warning checks and one skipped check. Cloud certification remains separate.

### Published-package upgrade — November 23, 2026

The published archive upgraded build 69 to build 70 on one Splunk Enterprise 10.4.4 and MCP Server 1.2.1 test search head. Splunk reported no restart requirement. Before-and-after readback matched all 17 MCP catalog entries and their enablement, including Create, Status, and Inspect. Pilot and provider settings, caller roles, 16 retained receipts, 22 owner-private draft records, and 21 owner-private native views also matched. The install required no MCP re-registration in this lab.

Discovery v3 reran Chat and Report through its saved MCP connection after the upgrade. Each one-page plan was approved without outline edits and inspection reported a complete 12-row synthetic sample. Constellation authored both plans through the existing OpenAI route. A fresh Status lookup agreed with each Create receipt, and both private Studio definitions exactly matched their editable drafts. All eight saved searches preserved the exact reviewed SPL base and the one-hour range. Both Studio views and both draft previews rendered 12 requests, three failures, a failure timeline, and a grouped service comparison.

Discovery used a temporary local Ollama planner during the walkthrough. The returned Splunk Web hostname hit a certificate warning in the in-app browser, so rendering was verified through the same signed-in lab instance at its already trusted address. This run covered one existing caller and synthetic data. Distinct-user, production, and Cloud qualification remain separate.

### Earlier MCP checks

Splunk MCP Server 1.2.1 accepted the generated Create, Status, and Inspect definitions in an isolated disabled namespace. Readback matched the execution mappings and required arguments. Removing the disabled test entries preserved every active catalog entry.

On the preceding lab build, an intentional empty source returned `needs_input/no_data`, with the same code on a fresh Status lookup. The reviewed retry saved a private native dashboard and matching draft. Safari also rendered the four-panel native views and editable drafts built from chat and report.

## 1.1.0-preview build 66

The installable MCP preview archive has SHA-256 `311b9712201d176500823f18660bcd8ac75e22ae84d840623da80d34673ee4a7`. The package contains 559 regular files beneath `constellation/`. It passed 689 Python tests, 151 frontend tests, the production build, and archive checks for macOS sidecars and local data. The packaged tool declarations and REST mappings were checked against the runtime. [Pilot evidence and setup](integrations/mcp-dashboard-pilot.md#build-evidence)

On build 65, a live Discovery chat and report each produced a private native Studio dashboard and matching Constellation draft through Ollama. A separate test through the existing signed-in Discovery connection created a private pair through OpenAI in 6.1 seconds. An explicit status call returned the same artifact IDs. Readback verified the definitions, caller ownership and synthetic search output. Opening the links in Splunk Web remained unverified in that lab.

Build 66 adds optional, current-user source inspection. Constellation's handler and sampling tests passed. Discovery's synthetic browser tests covered changes of scope, partial samples, late replies and plan review. Discovery also parsed synthetic index and SPL responses from the build 66 schema and implementation. Live inspection through the Splunk MCP gateway and distinct-user qualification are pending.

Local AppInspect 4.4.0 passed the MCP signature-specific check. Its general static-directory check rejected the JSON signature file at Splunk's documented registration path. This build is a single-search-head Enterprise lab preview. Cloud and production qualification remain pending. [Splunk MCP app registration](https://dev.splunk.com/enterprise/docs/devtools/splunkmcp/addmcptoapps)

## Earlier evidence

The [validation history](history/validation.md) retains every earlier dated section, package hash, failed candidate and bounded rerun. Development milestones are not all separate releases. The [changelog](../CHANGELOG.md) identifies included increments.

## Documentation assessment

The [documentation review](documentation-review.md) records the 1.0 editorial/content audit, image provenance, link checks and downloadable-guide verification. Those checks improve the documentation; they do not requalify unrelated runtime behavior.

**Next:** [Support scope](support-policy.md) · [Native coverage](native-coverage.md) · [Technical checklist](v1-readiness.md)
