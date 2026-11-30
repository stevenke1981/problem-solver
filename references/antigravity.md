# Antigravity (AGY) — Installation and Configuration Notes

Checked **2026-12-01** against the local Antigravity customization guide. Prefer the target host's live CLI/docs when behavior differs. Read this **only when working with Antigravity (AGY)**.

## Skills discovery and precedence

- **Workspace skills (highest priority):** `.agents/skills/<name>/SKILL.md` (also `.agent/`, `_agents/`, `_agent/`), walked hierarchically from the current working directory up to the repository root.
- **Global skills:** `~/.gemini/config/skills/<name>/SKILL.md` (direct child directory under `skills/`; nested subdirectories are not discovered). Shared `~/.agents/skills/<name>/SKILL.md` is also scanned, with `~/.gemini/config/skills/` taking precedence on name collisions.
- **Loading precedence (high → low):**
  1. Workspace hierarchical discovery (`.agents/`, `AGENTS.md`, `GEMINI.md`)
  2. Workspace declared configs (`skills.json`, `plugins.json`)
  3. Global discovery (`~/.gemini/config/`)
  4. Built-in customizations
  5. Global declared JSON configs
- **Progressive disclosure & reload:** Only `name` and `description` are injected when a session starts; the full `SKILL.md` loads on demand. Start a new conversation after installing or editing a skill before assuming it is active.
- **Never store backups inside `~/.gemini/config/skills/` or `~/.agents/skills/`** — backup directories containing `SKILL.md` will be discovered as duplicate skills.

## Rules, plugins, hooks, and MCP servers

- **Rules:** `AGENTS.md`, `GEMINI.md`, `.agents/rules/*.md`, `.agents/rules.json`.
- **Plugins:** `plugins/<name>/plugin.json` (can bundle skills, rules, and MCP configs — inspect before enabling third-party plugins).
- **Hooks:** `hooks.json` (lifecycle hooks).
- **MCP servers:** Configured via `mcp_config.json`. Lazy-loaded MCP tool schemas live under `<appDataDir>/mcp/<serverName>/`; read the tool schema before calling an unfamiliar lazy MCP tool, and verify a real call succeeds rather than assuming a configured server is connected.

## Shell & environment tips

- Each shell command runs in a fresh session (working directory changes and temporary env vars do not persist across separate tool calls).
- Long-running commands transition to background tasks automatically — wait for system completion notifications rather than polling in a loop.
