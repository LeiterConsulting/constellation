# Administrator-owned settings for the optional dashboard pilot.
# Keep this stanza app-private. Store no provider credentials here.

[pilot]

mode = off | probe | fixture | authoring
* off disables the pilot. probe verifies the caller's identity without running searches or saving.
* fixture creates a preset count dashboard. authoring uses the caller's selected model and guarded searches.
* Default: off

allowed_users = <comma-separated list>
* Exact Splunk account names authorized for this pilot. An empty list grants no access.
* Default: empty

allowed_index = <string>
* Required in fixture mode. One literal index matching [A-Za-z0-9_][A-Za-z0-9_.-]{0,119}.
* Default: empty

web_base = <string>
* Required in fixture and authoring modes. HTTPS Splunk Web base with terminal locale, such as /en-US.
* Include any proxy prefix. Omit credentials, query parameters, and fragments.
* Default: empty

authoring_provider = openai | ollama
* Required in authoring mode. Must match the caller's active Constellation provider.
* Default: empty

authoring_route = <string>
* Required in authoring mode. Use https://api.openai.com/v1 or the caller's exact saved Ollama origin.
* Omit a trailing slash on an Ollama origin. Store no credentials here.
* Default: empty

authoring_model = <string>
* Required in authoring mode. Exact model ID selected by the caller in Constellation.
* Default: empty

authoring_receipt_limit = <integer>
* Retained authoring receipts allowed per author. Range: 12–32.
* Values above 12 require exactly one allowed user.
* Default: 12
