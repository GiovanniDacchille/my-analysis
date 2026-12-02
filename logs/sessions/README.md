# OpenCode sessions, project my-analysis

Extracted on 12/02/2026 from OpenCode's own database (`~/.local/share/opencode/opencode.db`, with its WAL file), read-only, by a script in the Claude chat. One JSON file per session (`<date>_<session id>.json`: session info, then every message with its parts: text, reasoning, tool calls with inputs and outputs). Child sessions (sub-agents started by a session) have `parent_id` set.

`index.csv`: one row per session — id, parent, created (UTC), title, agent, model, variant, provider, OpenCode version, number of messages, cost, tokens.

305 sessions (128 top-level, 177 child), 11/05/2026 to 12/02/2026. Nothing was edited; a scan for API-key patterns found none. The database's account and credential tables were not read or exported.
