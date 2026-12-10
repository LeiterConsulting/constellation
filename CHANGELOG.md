# Changelog

## 1.1.5 — December 10, 2026

- Update the bundled HTML sanitizer to DOMPurify 3.5.1. [Security advisory](https://github.com/advisories/GHSA-hrxw-jjj6-2g2j)
- Verify the packaged dashboard preview, Discovery creation and receipt recovery, and both HTTPS links on a disposable Splunk Enterprise installation. [Release evidence](docs/validation.md#115-build-76)

## 1.1.4 — December 10, 2026

- Add administrator controls for the MCP dashboard pilot in Constellation Settings. Edit the mode, allowed users, approved provider and model, Splunk Web address, and receipt limit.
- Load existing local policy and confirm saved changes through Splunk's configuration endpoint. Use the same validation for Settings and the MCP runtime.
- Add field-level feedback for invalid settings and warnings for connection drift and receipt URLs that may be unreachable. [Release evidence](docs/validation.md#114-build-75)

## 1.1.3 — December 3, 2026

- Move the production bundle to Vite 8.3.8 and preserve the previous browser compilation targets.
- Resolve Splunk UI component exports consistently and keep bundled Lodash compatible with Splunk Web’s RequireJS loader.
- Update Splunk React Icons to 5.16.0, Splunk Themes to 1.13.0, TypeScript to 7.0.2, and Vitest to 5.1.1.
- Update the CI actions for checkout, Node.js setup, and Python setup. [Release evidence](docs/validation.md#113-build-74)

## 1.1.2 — December 3, 2026

- Add administrator-controlled certificate trust for direct OpenAI on a search head. Choose server defaults or a managed PEM CA bundle, and test the route with a key-free request before saving. [OpenAI certificate trust](docs/providers.md#openai-certificate-trust)

## 1.1.1 — December 3, 2026

- Register missing Constellation tools automatically during Splunk Enterprise app installation or upgrade when Splunk MCP Server is ready.
- Preserve existing definitions and enablement. Administrators continue to choose which tools to enable and which users can author dashboards.
- Document the Splunk Enterprise, MCP Server, and Discovery Tool versions used to verify each capability. [Capabilities chart](README.md#capabilities-by-version)
- Keep the registration JSON for deployments that need to retry registration. [Administrator runbook](docs/integrations/mcp-dashboard-pilot.md#register-the-mcp-tools)

## 1.1.0 — November 23, 2026

- Release the Constellation workspace with the opt-in Discovery dashboard pilot. The three MCP tools cover source inspection, creation, and receipt lookup.
- Retain focused recovery guidance across Create and Status, including the verified author's receipt headroom. The pilot defaults to off.
- Distribute administrator registration JSON separately from the Splunk installer. [Upgrade and qualification evidence](docs/validation.md#110-build-71)

## 1.1.0-preview.2 · MCP lab pilot

- Preserve actionable source, coverage, settings, and provider outcomes across Create and Status.
- Report the current author's receipt headroom and next expiration. Keep the default of 12 and allow up to 32 for an administrator-configured single-author lab.
- Distribute the MCP registration definitions beside the app so existing tool entries can be reused and fresh installs can register the same v1 names, schemas, and endpoints through Splunk MCP Server.
- Verify the published build 70 upgrade from lab build 69. The MCP catalog, pilot settings, retained receipts, drafts, and native views matched after the upgrade.
- Rerun Discovery chat and report creation against the installed build. Both four-panel dashboards returned a private Studio view and matching editable draft, and both rendered the expected synthetic totals. [Preview evidence](docs/validation.md#110-preview2-build-70)

## 1.1.0-preview · MCP lab pilot

- Add optional caller-scoped source inspection for Discovery dashboard cards. Return bounded field coverage before creation and keep full validation in Create.

- Package opt-in Splunk MCP declarations for dashboard creation and status lookup.
- Verify caller identity and argument transport in probe mode. Exercise private saves, link readback and duplicate recovery with fixed count recipes in fixture mode.
- Author reviewed Discovery chat and report briefs through the ordinary Splunk user's configured OpenAI or Ollama route. Require an exact administrator-approved provider, origin and model before inference.
- Document lab setup and live qualification in the [pilot runbook](docs/integrations/mcp-dashboard-pilot.md).

## 1.0.2 — October 30, 2026

- Compile eligible larger fresh SPL boards from a shared-source plan with explicit page membership, native bindings and destination-local row navigation. Keep the existing search and recovery budgets.
- Reuse compatible stats and identically bucketed timechart outputs without changing aliases, missing-value populations or explicit consumer projections.
- Remove unused model search declarations before dispatch, and reject overall KPI bindings to a grouped summary's last row.
- Separate basic larger Ollama/AITK source planning from page composition, combining compatible recipes and binding the second internal step to verified output fields within the existing recovery budget.
- Compute repeated aggregates once and retain their aliases through value copies. Keep one exact reference definition in focused repairs and expose explicitly named table additions after output verification.
- Compile unambiguous named numeric aggregate additions on selected ordinary tables locally, cloning shared sources and retaining all search/output validation. Ambiguous or compound requests retain model authoring.
- Validate numeric chart axes, both network endpoint sets and node-array alignment against actual output. Revalidate unchanged chain descendants when their parent changes.
- Give newly created stats-backed single values non-temporal display defaults and bounded precision for verified fractions, preserving explicit options and existing native work.
- Retain the general authoring path for requests outside the bounded initial planner; reject unavailable native chart families before inference.

- Qualify three eight-page, 24-chart creation/editing cycles per provider with ordinary authors, plus focused browser edits, native saves, cancellation and calculation probes. See [validation](docs/validation.md#102--october-30-2026).

## 1.0.1 — October 30, 2026

- Preview the active page's chart and input sources, including global inputs and auxiliary chart aliases, within the existing search limits. Resolve chain/report ancestry and cancel obsolete page work without changing native definitions.
- Reuse fresh unchanged query snapshots and refresh expired ones when a page is revisited. Keep partial, waiting and failed evidence distinct.
- Add optional owner-private save-operation receipts and bounded conflict diagnostics. Confirm uncertain writes by exact readback and retain genuine concurrent-edit conflicts.
- Keep a verified draft save successful when only the recent-draft pointer fails. Preserve draft schema 3, portable format 5, credential permissions and native save-new-copy behavior.

- Record final-package ordinary-author multi-page creation/editing, active-page browser checks and save-response/conflict recovery separately from the 1.0.0 evidence. See [validation](docs/validation.md#101--october-30-2026).

## Public-repository preparation — October 29, 2026

- Review reachable source/history, pull-request metadata, all release downloads and available Actions logs for publication hygiene.
- Collect alternative license filenames, README-based license declarations and upstream attribution notices; pin omitted package notices to reviewed sources and hashes.
- Add a dependency-notices supplement to accompany the unchanged 1.0 installer, and retain complete notices in future builds.
- Make current distribution guidance independent of repository visibility and document the owner's GitHub security-setting handoff.

## MIT licensing — October 29, 2026

- License first-party code and documentation under MIT, copyright 2026 Leiter Consulting.
- Align package metadata and current guidance, include the license in future app builds and the handoff, and accompany the existing 1.0 release with a standalone license. The qualified installer and runtime tag remain unchanged.

## Documentation refresh — October 29, 2026

- Reorganize current author/admin guidance and preserve dated engineering/validation history separately.
- Correct stale preview/AITK status and identify the unpublished rollback baseline.
- Add actual synthetic local UI screenshots, a linked documentation hub, troubleshooting and an illustrated PDF guide.
- Check local navigation/image provenance and include complete offline documentation in the handoff. The qualified 1.0 app bytes are unchanged.

## 1.0.0 — October 29, 2026

- Carry current/default input values and exact selected-source context into field inspection without storing those values in data scopes or sending results to models.
- Preserve compound requests by retaining general authoring when a narrow report-suffix plan cannot express the whole change.
- Load the Studio renderer on demand, with a recoverable loading/error boundary, preserve emitted module/CSS links and enforce an initial browser bundle budget.
- Establish the bounded Enterprise 1.0 support profile and immediate feedback/patch policy; independent reviews are post-release work under the product owner’s decision.
- Include the previously unpublished 0.35–0.43 increments below: native media/SVG assets, version-gated cascading inputs, compatible cross-instance dependencies, bounded complete CSV lookup transfer, ordinary macro inlining and report-context previews/edits.
- Qualify ordinary-author provider flows, native output/sharing, cancellation/delivery recovery and 0.43 upgrade/rollback on the recorded Enterprise targets.

## 0.43.0 — included in 1.0.0

- Run supported saved-report previews and chain transforms as the current user in the report’s original app, retaining its native reference and same-named lookup/macro distinctions.
- Compile explicit per-row report calculations from a small suffix plan into a fresh native chain and selected-table binding, preserving every existing source.
- Exclude incompatible typed search actions from report scopes; give report-backed tables verified field receipts and validate explicit appended-calculation display lists against actual output.
- Carry minimal report context through field inspection, draft data scopes and selected-element chat validation. Reject a changed report base or an edit that silently drops its app context.
- Bind app-qualified preview handles to the user/session and verify exact native job ownership before polling or cancellation. Keep bounded search limits and narrow read-only delivery recovery.
- Include compatible lookup/macro dependencies used by report chains through the existing two export choices, preserving unknown properties and fresh private destination objects.

## 0.42.0 — included in 1.0.0

- Include compatible CSV dependencies from explicitly copied report searches in their original app context, using current-user reads and unchanged native permissions.
- Give foreign report lookups distinct portable names, preserving same-named dependencies from different apps and unrelated native properties. Keep the version-5 file format and existing export choices.
- Refuse report copies that would lose unresolved app-specific dependencies; require native review for app-dependent transforms chained to foreign reports.
- Stop foreign-report lookup previews before dispatch in the wrong app, with a native-Studio or portable-copy instruction instead of misleading same-name results. Remove blanket retry advice from failed previews so permanent context/permission issues retain their specific guidance.

## 0.41.0 — included in 1.0.0

- Transfer supported filtered and time-based CSV definitions through fresh private native copies, retaining timestamp formats, offset windows and temporal match-count defaults.
- Validate bounded field/literal filter predicates and required CSV columns; reject pipelines, dynamic expressions and unsupported rules before writes. Filters remain native configuration and are never appended to dashboard searches.
- Preserve exact `_time` CSV text with a collision-aware internal read projection, avoiding native results formatting without changing source files or dashboard queries.
- Write portable version 5 and retain readers 1–4. Explain that complete backing CSV exports include rows hidden by lookup filters, using the existing single export option.

## 0.40.0 — included in 1.0.0

- Transfer complete static CSV tables up to 5,000 rows and 1 MB each using dedicated paginated current-user reads. Ordinary dashboard previews retain their 200-row/five-second limits.
- Preserve supported case-insensitive, CIDR, wildcard, match-count and fallback settings through fresh private native lookup definitions, with exact metadata/content/privacy readback.
- Reject partial, changed, shadowed or unsupported lookup reads rather than exporting a sample. Preserve unrelated native properties and never overwrite, widen permissions or replay uncertain imports.
- Align portable export/read limits with UTF-8 upload bytes so Unicode files cannot pass export then exceed import limits.
- Write portable version 4 with integrity-bound matching options; retain version-1/2/3 readers and legacy lookup-receipt comparison. Keep the existing single dependency-export option.

## 0.39.0 — included in 1.0.0

- Add one portable-export option for complete small static CSV lookup data and compatible ordinary macro inlining; preserve existing native objects and unrelated dashboard properties.
- Resolve nested/parameterized macros with bounded arity, cycle and read-only checks. Fingerprint native definitions and detect destination mismatches instead of accepting a same-name dependency blindly.
- Import CSVs under fresh private names with caller-native permissions, fixed secure staging, exact content/privacy readback and literal query remapping. Never replace existing files, broaden ACLs or replay uncertain writes.
- Support guarded static CSV reads and compatible macro expansion in bounded previews and selected-source validation. Keep scripted/KV/advanced lookup matching and eval/validation macros native-only.
- Recognize only exact successful CSV INFO notices without relaxing warning, completion, resource or result limits. Compare lookup content independently of native field-metadata ordering.
- Write portable version 3, retain version-1/2 readers, and explain native sharing/app-context requirements in the existing dialog.
- Record final-package creation/editing checks across all three providers, including a retained OpenAI creation rejection and successful independent rerun. This remains a development preview.

## 0.38.0 — included in 1.0.0

- Add upload/reuse and portable transfer of passive SVG choropleth maps through Studio’s native image collection, preserving bindings, handlers and geometry on selected replacement.
- Compile existing-map field/selection bindings from a typed action to avoid nested JSON encoding while preserving unknown native work.
- Supply bounded path-ID metadata to the agent without artwork bytes; validate changed bindings against accessible native SVGs under the caller’s permissions.
- Bundle supported same-origin packaged media, detecting actual raster signatures when Splunk serves WebP at a PNG URL. Keep external resources and dynamic slots outside transfer.
- Check destination report/index/lookup/macro/source dependencies before shared writes. Offer explicit compatible-report search inclusion with viewer execution and no schedules, caches or owner privileges.
- Read version-1 portable files and write version 2 with dependency receipts. Preserve native assets, private drafts and unknown properties without a migration or permission expansion.
- Allow new derived category aliases to read a masked measurement while retaining protection against source-field overwrite, refill and extraction. Clarify SVG token/control authoring and fix map-library switching.
- Record bounded provider, transfer, native rendering and permission evidence separately in [validation](docs/validation.md); complete parity remains open.

## 0.37.0 — included in 1.0.0

- Added native SVG icon upload/reuse and an icon registry beside shared raster images, with passive SVG and byte validation.
- Added reviewed portable dashboard export/import with collection-aware assets, SHA-256 checksums and fresh destination reference mapping; no new privileges or external service.
- Preserved decorative icons without invented searches, selected metric bindings and unrelated native properties. Fixed stale library reads and HTTP-host checksum/placement failures.
- Kept shared-upload disclosure and transfer controls in the existing media/export/import flows; clarified the dashboard-file import label.

## 0.36.0 - Unreleased

- Add a shared Studio image picker/upload in More, with native permissions, explicit sharing language, selected-image replacement and additive absolute-page placement. Resolve bounded native raster references in preview; retain media references on native saves and explain cross-instance dependencies.
- Preserve literal query-token dependencies in inert search/chain snapshots without unsupported chain extension. Retain original input/reset defaults and gate native automatic cascading reset at Splunk 10.4.
- Compile small new global dropdown/multiselect actions with canonical native DOS mappings, All/first/none modes and additive placement. Check newly introduced query-token cycles and explicit menu counts; partial source-only work cannot satisfy a complete menu request.
- Integrate the approved Constellation identity in the theme-aware title, six native launcher assets and README. Keep source artwork, banners and export tooling outside the installed app.
- Preserve provider adapters, search/measurement validation, credential boundaries and native unknown-property preservation. This increment remains a development preview with explicit native coverage limits.

## 0.35.0 - Unreleased

- Add bounded geographic coordinate, size, area-value and inline SVG identifier checks without geocoding, fetching assets or inventing missing values. Supply attributed map-layer and SVG guidance to native authoring.
- Extend small native creation plans to explicit marker/bubble maps and a supplied literal/data-URI SVG. Compile nested layers, source bindings, a neutral SVG color scale and page geometry through all existing validators.
- Keep append-only native planning's verified base search on the server during initial requests and repair. Field metadata, units and constraints remain in model context; the compiler retains the exact selected query and scope.
- Enable native read-only `geostats`, `geom` and `iplocation` within the existing query/time/result guards. Recognize singular explicit chart counts.
- Record ordinary-user geographic/freezer provider checks, exact browser-selected map edits and a separate user-confirmed native SVG render/click check. Retain broader asset, interaction, input and deployment qualification gates.

## 0.34.0 - 2026-10-28

- Separate documented native visualization/option release boundaries from the embedded renderer, including timeline, network and treemap availability. Preserve unchanged imports and show an unavailable-version notice in the preview.
- Add bounded actual-output checks and attributed guidance for Sankey, parallel coordinates, timeline, link/network graphs, pie and punchcard source shapes. Native timelines use adapted `_time` or explicitly converted timestamp strings.
- Compile small native-chart creation plans into ordinary guarded searches, source bindings and pages; use explicit flat chart membership for Ollama, full-width single/odd-final charts and meaningful page-derived fallback titles. Existing dashboards and advanced configuration keep targeted native editing.
- Compile exact selected-chart literal token interactions without inference, retaining native event checks and all ordinary validators. Dynamic/compound requests keep model authoring.
- Reject silent substitutions for explicitly requested native chart families and validate supported event names, inherited handlers after type changes and event-filter placement.
- Add portable authored synthetic chart fixtures and preserve all existing scope, permission, measurement, recovery and persistence guards.
- Publish the exact qualified app archive with an updated user guide, documentation bundle and checksums. This release includes the previously unpublished 0.32 and 0.33 increments; it remains a private development preview.

## 0.33.0 - Unreleased

- Resolve readable saved-report references and chains for guarded current-user preview replay, with explicit differences from native schedules, permissions and app context. Selected imported reports supply field context without manually pasting SPL.
- Validate changed literal options against pinned structural contracts across the embedded visualization/input inventory, preserving unchanged and unknown properties. Report reference changes retain scope, population and read-only guards.
- Preserve original reset defaults separately from restored token snapshots, retain local reset/unset interactions, and distinguish waiting inputs from failed searches. New unset actions require the qualified 10.4 boundary.
- Add metadata-only extension discovery to Environment checks without downloading or executing extension code. Native extension rendering remains a qualification gate.
- Improve per-column table guidance and repair feedback for exact field names and object shapes.

## 0.32.0 - Unreleased

- Add a versioned inventory of 29 embedded Studio visualization types and 822 option entries, with relevant option contracts, attributed feature recipes and a dependency drift check.
- Retrieve using durable requirements and selection; retain guidance through compact/focused model requests.
- Guard older native missing-bucket rendering and compile count-backed gaps on newer targets; explicit zero fill is labelled.
- Validate native table cell shapes and array output; compile verified sparkline column styling for every row while preserving queries and unrelated work.
- Materialize known missing native object parents as explicit edits; recognize native decorative connectors without requiring a search.
- Check direct source-field selections in advanced visualization/input options against actual output. Preserve all existing execution, permission and atomic validation boundaries.

## 0.31.1 - 2026-10-28

- Keep unavailable explicit draft links unopened instead of saving an unwanted blank draft or replacing the active preference. The existing New dashboard and Dashboards actions resume persistence only after an explicit document choice.
- Verify foreign/deleted links, refresh, library open/close, deliberate new creation and owned-draft reopening in the installed browser. Preserve original drafts and preferences on both tested Enterprise versions.
- Record overlapping non-admin creation/editing, delivery recovery, cooperative Stop, peer denial and independent temperature/population probes. Separate the 18-flow backend cohort from the three final-package provider flows and additional browser checks.
- Publish the latest development preview with the exact qualified app bytes, user guide, documentation bundle and SHA-256 receipts. Improve the README's download/setup path and retain explicit 1.0 qualification limits.

## 0.31.0 - 2026-10-27

- Prioritize useful extracted fields before the native inspection cap, exclude raw event text and retain intact leading rows within the existing byte bound. Mark reduced inspection samples partial; ordinary previews still reject oversized results.
- Reuse a defensive index-catalog snapshot only within one authenticated request. Preserve fresh metadata for new requests/users and actual current-user search validation.
- Pin persistent driver configuration to the runtime fingerprint so in-place updates load changed Python behavior while preserving privileged/control separation.
- Compile exact selected-table sorts and existing return-button label changes without inference when verified scope, output, destination and geometry make the edit unambiguous. Retain ordinary validation and fallback for broader requests.
- Reject newly changed real-data bindings containing SPL-style eval/sort commands. Classify native connection-wrapper timeouts as service interruptions rather than spending query/model repairs.
- Record wide-data and scoped-edit qualification on both tested Enterprise versions, preserving earlier failures and the second-target AITK permission boundary.

## 0.30.0 - 2026-10-27

- Give compact search recipes distinct stats, timechart and raw-table shapes. Models no longer need to fill irrelevant empty properties; runtime retains the old complete form without discarding populated or unknown fields.
- Prefer verified recipes in Ollama's flat first-draft plan as well as AITK's composition. Preserve the pipeline alternative for unsupported calculations, exact chart/page counts, current-user native searches and all final validation.
- Keep the same interface, credentials, draft schema and recovery bounds. Provider qualification and remaining 1.0 gates are recorded in [validation](docs/validation.md).

## 0.29.0 - 2026-10-27

- Use a flat bounded chart list for eligible Ollama creation, with explicit page membership and exact-count schema/runtime checks. Compile through existing native composition and validation; never drop extras or invent missing charts.
- Keep late compact first-draft repairs in the short plan format against the original empty document. Recompile the complete uncommitted goal with cached search evidence and every final validator; retain ordinary repair for existing/advanced work.
- Compile a redundant linked-detail timechart grouping only for a verified single selection and matching fixed aliases. Preserve explicit split-series requests, Overview, supplied searches and advanced expressions.
- Keep an explicit all-observations requirement through temperature-only queries as well as summaries. Remove only the exact cutoff already supplied by the measurement mask; reject ambiguous temperature filters and retain shared-population revisions. Give precise recipe-shape feedback.
- Retain exact inspected-field stored-unit assertions and common “is in” declarations in the existing source-scoped definitions. Keep questions, alternatives, hypotheses, negatives and conversions unconfirmed.
- Omit redundant optional unit follow-ons only with scoped user evidence, retaining unresolved/mixed fields, name conflicts and display conversions. Invalidate stale suggestions when definitions change.
- Preserve AITK recipes, OpenAI/native editing paths, permissions, draft schema, UI controls and recovery bounds. Qualification is recorded in [validation](docs/validation.md).

## 0.28.0 - 2026-10-27

- Enable common compact stats/timechart/raw-table recipes through the tested AITK strategy; retain Ollama’s prior pipeline format after exploratory recipe-schema failures. Compile plans from verified inputs into matching SPL and native output bindings. Retain pipeline/native alternatives, real search validation and all existing guards.
- Keep native catalog timestamp semantics independent of sample serialization; reject unsupported numeric inputs and give field-specific feedback.
- Default ordinary first-draft row navigation to its destination page. Clone shared searches and retain Overview across detail selections without extra wording; preserve focus, masks, ranges and unrelated properties.
- Compile an explicit verified raw-field list into one eligible new table's positive projection and display binding before actual output validation. Preserve imported/advanced/ambiguous work.
- Give exact received/required chart counts during compact recovery and keep metrics requested together in one summary panel. Add numerical recipe evidence without UI controls or larger budgets.
- Retain exploratory failures separately from final non-admin provider qualification.

## 0.27.0 - 2026-10-27

- Compile omitted separators in fresh compact SPL tables only when the complete post-stats eval is recognized self-round/strftime formatting. Preserve expressions, quoted format strings, scope and unrelated panels; leave unknown expressions to native validation.
- Prefer separate formatting eval commands and give controlled comma/string-quote feedback. Retain actual search, output, measurement, native, placement and preservation checks, existing budgets and the same UI.
- Record a longer ordinary-user soak across OpenAI, Ollama and managed AITK, including real CPU/reachability/freezer sources, independent numeric probes, delivery faults, cancellation and private persistence. See validation for exact results and remaining 1.0 gates.

## 0.26.0 - 2026-10-27

- Recover bounded pending draft changes after refresh, reconcile exact intermediate/readback saves and retain unrelated revision conflicts. Never replay an interrupted agent request or blindly repeat writes.
- Make Stop dispatch cancellation once per created run and prevent an aborted run from starting. Retain upstream cancellation limits.
- Qualify bounded three-author load, pending-save races, delivery recovery and private native copies on the exact package; record limits and retained failures.

## 0.25.0 - 2026-10-27

- Retry explicit read operations once within their original deadlines, including native readback and owned search-result polling. Never replay inference, dispatch, settings/draft writes or native saves.
- Keep waiting for the validated reply when original author delivery drops while its handler is running. Preserve Stop, terminal-state handling, the delivery deadline and acknowledgement cleanup; use the existing progress line to explain reconnection.
- Classify exhausted native transport as service unavailability rather than invalid SPL. Retain cancellation, certificate checks, current-user identity and ordinary validation; do not send transport failures through query/model repair.
- Recognize explicit named/distinct/separate page counts for bounded compact creation. Preflight an overlong literal label for a fixed-size selected button before inference.
- Validate explicit verified raw-table field lists during blank creation against actual output and visible columns. Keep existing dashboards, ambiguous targets and advanced bindings outside this narrow check.
- Record repeated non-admin CPU/reachability flows, independent missing-data and filter probes, and retained exploratory failures. No controls, privileges, provider credentials or draft migrations are added.

## 0.24.0 - 2026-10-27

- Keep canvas element selection within the visible active page and allow scrolling while picking; prevent native click focus from replacing explicit selection. Preserve the existing interface and native geometry.
- Compile existing table routes as guarded plans: safe destination filters, shared-source cloning, native links and optional return navigation. Explicit selected-table reroutes use a compact verified-field schema and preserve unrelated native work.
- Add selected-button navigation plans that retain geometry and check the requested label/destination. Correct a validator that mistook a button targeting “Device details” for a table-row request.
- Compile focused page name/purpose plans into native labels and draft-only purposes. Put the current request after history and reject stale responses that do not perform an explicit selected-page rename.
- Scope an explicit aggregate addition to one exclusive selected-table search pipeline and verified old/new output columns; expose new columns only after actual search validation.
- Enforce compact-plan format for schema-ignoring replies, retain compact repair before a staged candidate exists, and reject unrequested duplicate cross-page chart placements on exact-count new dashboards.
- Admit explicit three/four-page compact goals within eight charts and existing context, search and recovery bounds. Advanced/ambiguous work retains ordinary authoring.
- Strengthen independent-measurement checks for Wi-Fi-only aggregates and field counts after a temperature filter; recognize retaining/preserving intent without widening unknown predicates.
- Expand benchmark v2 to twelve tasks, including eight-chart/four-page creation and edits within a 32-chart dashboard. Check concrete row populations, navigation and preserved unknown/shared configuration. All applicable criteria remain hard gates. No new user controls or automatic model routing.

## 0.23.0 - 2026-10-26

- Replace coordinated navigation actions for the exact selected-table row-detail follow-on with one small analytical plan. Compile IDs, pre-aggregation filters, wildcard defaults, page placement and Back navigation locally; preserve original sources, projections and page geometry.
- Recompile failed transient detail plans against the original document and reuse successful search checks within unchanged model/search/time bounds. Require final navigation and preservation postconditions alongside actual query/output validation.
- Keep detail-plan metadata compact and cap its requested output at 3,500 tokens. Preserve ordinary authoring for broader requests, files, existing navigation and SPL2.
- Give wide tables a full row in ordinary new compact compositions; retain existing and explicit geometry.
- Add a versioned, opt-in synthetic task benchmark with independent numeric/native checks, weighted deterministic results, noncompensating hard gates and separate first-response/call/latency evidence. Keep results advisory and the everyday UI unchanged.
- Record repeated ordinary-user real-data provider flows, independent cutoff/Wi-Fi probes and native Studio checks. The qualified row-detail path improves; broader model/deployment/1.0 gates remain open.

## 0.22.0 - 2026-10-26

- Rank the inspected starter shortlist by usable field evidence while retaining an explicitly preferred source. Keep the same three-scope inspection bound and editable prompts.
- Start field-backed suggestions with one focused page; users can edit the request or extend it through conversation. Explicit bounded one-page Ollama/AITK creation now uses the existing compact native composer, retaining all execution and document validation.
- Encode distinct axis, single-value and table shapes in ordinary/foundation/compact provider schemas: nonempty axes and series, exactly one single-value field, and empty-axis table projections. Runtime guards remain authoritative.
- Replace circular unit-verification questions with an editable stored-unit declaration when a field-name hint exists. Pure confirmations of one observed field on an existing board update scoped context without inference or dashboard edits; other goals retain normal authoring.
- Restrict local unit and missing-reading follow-ons to fields referenced by the current charts and their chain dependencies. Preserve other relevant model suggestions and user preferences.
- Show updated field context clearly and retain model-request/search-check/time evidence in optional Activity for successful turns.
- Recover narrowly recognizable native string encoding for existing source IDs and quoted table frame bindings. Unknown references, expressions and malformed structures retain validation/repair. Clarify that row links preserve the source table and use separate detail sources.
- Select the target table or trend when choosing a local row-detail or baseline suggestion, with visible focus and editable wording. Ignore stale suggestion targets.
- For the exact suggested row-detail request, use evidence-scoped typed tools and require a filtered destination and return navigation while preserving existing sources, projections and page geometry. General editing keeps its normal tool set.
- Distinguish Ollama timeouts from endpoint/TLS connection failures without replaying an inference request.
- Record first-use provider results and retained failures: final OpenAI multi-page/native flow passed; AITK completed the browser flow and a one-call final navigation replay; Ollama detail-page extension remains a 1.0 blocker.
- Keep draft schema 3, provider authority, credential handling, search/model budgets and native output contracts unchanged.

## 0.21.0 - 2026-10-26

- Calculate field presence, finite numeric values, missing rows and multivalue evidence from the same bounded current-user verbose preview for both indexes and existing searches. Use an inspection-only 201-row SPL limit and prioritize meaningful fields in wide schemas, retaining the original native/base query. Keep zero distinct from absent/nonnumeric readings; return metadata only.
- Separate platform facts, field-name hints and explicit user definitions. Retain supported recorded-unit and short meaning declarations with their selected data scope across conversation, save/reopen and refresh; clear associations when changing source/search/language.
- Ask one recorded-unit question before an ambiguous temperature cutoff. Bind a short unit answer only after an unambiguous question about one observed field, and resume the saved goal with the confirmed definition.
- Use unit provenance and sparse measurement coverage in starting questions and follow-ons. Keep an optional field-context disclosure in the existing data chooser, with relevant measurements first and explicit sample-only caveats.
- Prefer explicit response-time measurements over generic duration fields; exclude counter-evidence fields from outcome/entity suggestions and ask about undefined numeric meanings before proposing calculations.
- Reject narrow zero imputation of known sparse measurements and their recognized aggregate aliases through ordinary bounded repair. No query is rewritten by this guard; arbitrary expression lineage and general SPL2 semantics remain outside its scope.
- Keep explicit table-only calculations on their selected target. Clone a changed shared SPL source for that table atomically, preserving other consumers, and reject unrelated changes before staging.
- Extend the exact selected-table full-width operation to eligible absolute pages with several unchanged charts. Place the table below all other page items and preserve its height, searches and unrelated geometry. Give explicit feedback when an edit appends duplicate ordinary placements.
- Separate table columns from chart series in both ordinary and compact provider schemas: up to 80 verified table columns, eight numeric chart series, and empty-list tables for all returned columns. Give actual shape/count feedback. Navigation-width feedback includes exact required bounds.
- Keep draft schema 3, provider permissions, native output and model/search/time limits unchanged. New field definitions are an optional bounded extension of the existing data-context sidecar.

## 0.20.0 - 2026-10-26

- Replace index-name starter cards with outcome-oriented questions grounded in bounded current-user field inspection. Prefer the last selected dataset within the workspace session and inspect at most three candidate scopes, with short-lived in-memory reuse and cancellation.
- Rank public dataset activity before internal logs within the existing metadata-search limit, so internal sourcetypes cannot crowd useful datasets out of the starting shortlist.
- Prepare starter questions directly in the editable conversation, showing the selected data/time context. Keep data selection available and preserve an already-written question when opening it.
- Offer field-backed questions after manual inspection and preserve the grain of existing aggregate searches rather than inventing a time axis.
- Use conversation, standing requirements and current element/page context for follow-ons. Replace generic or empty cards with concrete eligible baselines, filters, detail navigation and measurement-coverage requests; avoid exact repeats and honor declined suggestions.
- Retain the displayed follow-ons across refreshes using the existing private draft format. Keep a failed request ready in the composer without overwriting newer unsent text, and wait for connection loading before allowing submission.
- Strengthen creation/focused/table-edit next-step guidance while retaining focused prompt-size limits, model/search budgets, permissions, validation and draft schema 3. Field metadata returned after authoring stays separate from persisted drafts and result values.
- Prefer explicit-width numeric histogram bins for bounded SPL previews and give specific automatic-binning timeout feedback. Preserve the original distribution request, source, population and range; do not rewrite queries or relax validation.

## 0.19.1 - 2026-10-26

- Resize the dashboard preview vertically to the space available beneath its controls, replacing the fixed 700-pixel renderer height.
- Recalculate after window, toolbar, status and dock/float layout changes. Preserve native dashboard geometry, page state and scrolling for tall pages; keep a usable minimum height in very short windows.

## 0.19.0 - 2026-10-26

- Inspect existing-search fields in verbose mode under the same current-user, scope, time, row and resource limits; regular previews retain fast mode.
- Keep allowlisted completion metadata on dataset profiles and show a concise partial-sample notice in the existing data dialog.
- Retain declared all-null output columns only when conservative SPL provenance traces them to inspected fields; reject missing aliases and unverified nullable calculations without replacing missing measurements with zero.
- Route affirmative completion claims on an unchanged blank real-data canvas through bounded recovery.
- Normalize only known existing native structure IDs/kinds supplied as plain text, keeping layout/binding validation and unknown properties intact. Give specific chart-shape and layout-edit repair guidance.
- Apply the exact selected-table full-width/below-trend operation locally on eligible two-chart pages, preserving unrelated work and validating canvas bounds. Ambiguous or complex requests retain normal authoring.
- Revise recognized self-rounding in a table’s trailing pure formatting steps when changing precision, so an earlier whole-number round cannot silently defeat a later decimal-format request. Preserve intervening filters/calculations.
- Keep each workspace URL bound to its current private draft so refresh cannot switch to another session’s most recently opened draft.
- Keep draft schema 3, provider permissions and model/search/time budgets unchanged. Transport investigation and sparse/partial-data qualification are recorded in [validation](docs/validation.md); the historical REST delivery cause remains unconfirmed.

## 0.18.0 - 2026-10-26

- Treat native HTTP 204 preview results as pending and poll the same owned job within the existing deadline, rather than misclassifying the response as invalid SPL.
- Bind every run read/mutation to its stored session owner as well as the handle signature; reject a foreign nonce re-signed with a caller-owned key.
- Recover an already validated authoring reply through the independent control route when original REST delivery stalls. Keep session-bound access, five-minute expiry, bounded private storage, acknowledgement cleanup and Stop protection; never replay inference.
- Correct narrowly recognized missing commas between complete post-aggregate table-formatting assignments, retaining native query validation and unrelated work.
- Reject changed native rectangles or canvas shrinkage that newly clips data charts/inputs; provide exact canvas dimensions for bounded repair while preserving unchanged imports.
- Require both requested pages in compact constrained output and server-side validation, preventing an avoidable missing-destination repair.
- Keep current-user search and persistence permissions, provider adapters and atomic dashboard validation intact.

## 0.17.0 - 2026-10-25

- Reduce first-draft output for bounded two-page Ollama/AITK goals through a compact proposal that expands to existing scoped search/chart/page/navigation actions. Ordinary chart layouts receive readable spacing without model-authored pixel repetition; advanced native edits remain available.
- Use dedicated guidance and an exact eligible-field schema for table-only formatting, with the document retained server-side for compilation and all normal validation. Fail before inference when no numeric output can be verified.
- Compile narrow verified table-projection repairs and exact misplaced temperature-cutoff corrections without spending another model call. Keep independent measurements and all normal search/binding checks.
- Fit literal navigation-button labels into clear canvas space; preserve neighbouring geometry and untouched imported controls.
- Keep focused editing separate from creation-stage instructions. Repair from the exact staged candidate without sending a duplicate copy of its old wire proposal. Keep model-visible output limits synchronized with compact and repair requests.
- Retain model/query/time limits, current-user execution, atomic failure behavior, native output and the existing canvas/conversation interface. Repeated real-data qualification and remaining 1.0 gates are recorded in [validation](docs/validation.md).

## 0.16.0 - 2026-10-25

- Harden shared AITK inference after an independent agent security review: verify connection/collection writers, trusted owners/execution namespace and native legacy precedence before submitting a job.
- Add owner-only OpenAI key custody and fixed inference/model-discovery routes. Ordinary authors need no credential-store capabilities; saved keys never return to the main app or browser.
- Add explicit native transport timeouts and preserve current-user search/draft/native-save authority. Keep main/control handlers separate from both privileged entries.
- Repair an exact invalid timechart axis from verified `_time` output, then rerun validation without spending another model call. Keep failed-turn atomicity and existing recovery budgets.
- Clarify the collapsed AITK setup guide and security/deployment boundaries. See [review](docs/security-review.md) and [validation](docs/validation.md) for evidence and remaining gates.

## 0.15.0 — Shared AITK inference

- Add an opt-in, administrator-controlled inference handler so authorized dashboard authors do not need stored-credential or AITK configuration access. Keep data searches and persistence under the author’s permissions.
- Pin connection, execution namespace and role audience; encode prompt bytes into a fixed synthetic pipeline. Bound concurrency, completion size and time, reclaim partial/expired crash receipts, preserve cooperative Stop, and attempt privileged-job cleanup on exit.
- Separate native handler entry modules/cache identities, expose the approved connection in Settings, and document setup, revocation and privileged review requirements. Keep direct/native AITK behavior separate.

## 0.14.2 — Verified table formatting recovery

- Keep explicit “do not add/remove columns” preservation clauses on the formatting-only route while retaining broader-edit checks for subsequent calculations.
- Reject new or changed `options.formatTable` objects: the authoring action must compile into executable native SPL, not an option Studio ignores. Preserve unchanged imported properties.
- Add a regression for the misplaced action, bounded repair and readable timestamp output. Record AITK 6.2 access and native-rendering checks separately from inference-only author qualification.

## 0.14.1 — AITK setup guidance preview

- Add a collapsed AITK setup guide in Settings with native connection/search links, author-versus-maintainer permissions, capacity checks and a synthetic intended-user test.
- Distinguish native stored-credential access denial from an unavailable connection, using fixed guidance without exposing logs or changing permissions.
- Include administrator setup instructions in the private handoff documentation. The ordinary-user AITK credential-access gate remains open; this is not 1.0 qualification.

## 0.13.0 — Measurement and table recovery preview

- Compile explicit Fahrenheit temperature exclusions at the measurement boundary for changed scoped SPL, protecting ordinary aggregates including latest while preserving independent Wi-Fi events.
- Inspect selected table output metadata and compile typed formatting without rebuilding aggregations, aliases or navigation. Restrict formatting-only actions and hide evidence-dependent actions during creation.
- Revalidate existing bindings after search edits and report the actual missing aliases in recovery feedback.
- Preserve native Studio output, draft schema 3, existing provider budgets and the compact canvas UI.

## 0.12.0 — Responsive authoring preview

- Show real authoring stages and elapsed time beside a persistent Stop control. Add bounded session-owned receipts and cooperative cancellation of native inference/validation jobs. Direct provider calls may still finish upstream.
- Apply exact selected-chart renames and line/area switches locally; remove the redundant first-turn client probe.
- Compact canvas controls, retain source/time context, and disclose search details and focus selection. Remove the empty legacy host header without hiding Splunk navigation.
- Isolate the canvas from unrelated typing/dialog updates; let users stop field inspection while retaining their goal.
- Keep atomic changes, provider budgets, draft schema 3 and ordinary native Studio output.


This repository begins with the 0.7.1 development preview. Version history below summarizes implemented behavior; it is not a record of production releases or certification.

## 0.11.2 development preview

- Encode unambiguous raw chart text and native DOS binding strings on known property paths before existing feature/output-field validation, avoiding repeated nested-JSON failures during focused edits.
- Retain rejection of malformed JSON containers/quoted strings and nonexistent output fields.

## 0.11.1 development preview

- Repair exact new entity-equality predicates only when verified table-row token/navigation intent identifies the destination search; preserve unrelated and untouched queries.
- Detect a narrow shared-aggregate population error when the user explicitly requires independent measurements, and provide conditional-aggregation feedback before execution.
- Retain independent synthetic analytical probes and the pre-fix failures alongside fresh installed-provider reruns.

## 0.11.0 development preview

- Add typed dashboard text and verified SPL entity-filter actions, reducing fragile model-generated quoting while retaining native Studio output.
- Reject the literal-asterisk `where` filter trap in new/revised searches and provide actionable feedback to automatic recovery.
- Compile a new page/button reference together when both actions specify the same placement; retain strict errors for missing or conflicting elements.
- Use compact selected-element editing guidance with the existing feature/search guards and unchanged recovery budgets.
- Identify missing layout references precisely and show numerical failed-request recovery evidence under the existing Activity disclosure.
- Record repeated installed-provider tests, independent synthetic transformation checks and the remaining 1.0 gates in the qualification documentation.

## 0.10.0 development preview

- Expose reported/unknown model capacity, output risks, small-test scope and numerical usage in Settings; clear stale diagnostics when connection fields change.
- Build new multi-page Ollama/AITK dashboards in bounded internal stages, retaining stable page identity and applying only a complete validated result.
- Compile scoped searches, charts and tokens from typed actions; preserve native properties while validating actual output fields.
- Combine independent validation failures, reuse successful searches and retain the latest recovery feedback within context budgets.
- Improve provider-native recovery roles, empty/truncated completion errors, native field bindings, event-count syntax and DOS/SPL formatting diagnostics.
- Exercise real-data Ollama creation/refinement and the AITK multi-page/native-handoff journey with a sufficient connection budget. Retain model/environment qualification limits; this is not 1.0 acceptance.

## 0.9.0

- Make native saves explicit private copies and let the author choose the destination Splunk app; expose standard native dashboard navigation and links.
- Fix ordinary-user draft creation by verifying the private namespace instead of attempting privileged ACL changes.
- Separate secretless provider preferences from encrypted keys; explain direct-key permission requirements before entry.
- Verify owner-only credential ACLs before writing a new key.
- Stage repair candidates so subsequent model replies can patch a rejected proposal without losing earlier construction; apply only the fully validated transaction.
- Normalize exact typed structure geometry and fit changed native button labels only into clear space, preserving unrelated properties.
- Improve modal focus return, setup loading/retry, library pagination/empty states, attachment/import errors and failed/native-only preview messages.
- Render safe conversational Markdown, collapse long descriptions and add a first-user/native-handoff guide.

## 0.8.0

- Track short-lived current-user preview jobs, including completion, truncation, resource finalization, cancellation and stale snapshots.
- Keep a user-editable dashboard brief independent of the rolling conversation, with verified scope and page purposes supplied separately.
- Retain up to ten material dashboard versions within a 4 MB history budget; restore across refresh/reopen while keeping the current conversation.
- Migrate older drafts sequentially to schema 3 without rewriting unknown future formats.
- Simplify secondary controls under More and replace misleading pending-search error panels with a waiting state.
- Check explicitly named row-drilldown destinations and verify table handler fields against search output.
- Accept equivalent simple dataset-prefix formatting while rejecting broader search scopes; provide source-specific repair feedback.
- Distinguish OpenAI timeouts from connection failures, with a bounded 90-second generation wait and no blind transport retry.
- Add synthetic journey regressions across recovery, focus edits, navigation, draft switching, revision restore and failure preservation.

## 0.7.1

- Persist the last-opened draft independently from document edits.
- Infer an unambiguous supported time window for direct blank-canvas requests.
- Reuse unchanged search previews and inspected UI field metadata.
- Match the one-shot result request to the 200-row preview budget.
- Protect chart/input placement and native navigation-button label height.
- Improve selection scrolling, build progress and recovered response copy.
- Add reviewed repository documentation, publication checks and CI.

## Earlier development milestones

- **0.7.0:** bounded automatic recovery, typed pages/navigation and directed element selection.
- **0.6.x:** private persistent drafts/conversations, recoverable library management, actual-data grounding and search validation.
- **0.5.0:** blank-canvas creation and contextual prompts.
- **0.4.0:** native PDF interaction exercises, Ollama and AITK adapters, retained provider connections and modality guards.
- **0.3.0:** broader native definition authoring and image/sketch interpretation.
- **0.1.x–0.2.x:** embedded Studio renderer, canvas/conversation shell, native copy saves and direct OpenAI Settings.

See [validation scope](docs/validation.md) and [release gates](docs/roadmap.md) for the limits of these milestones.
