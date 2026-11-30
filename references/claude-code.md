# Claude Code / Claude Desktop — Installation and Configuration Notes

Written **2026-11-17** against Claude Code 2.1.x. This is a reference, not a test record. Prefer the target host's actual `claude --version` and `claude <cmd> --help`. Read this **only when working with Claude Code or the Claude desktop app**.

## Identify the host

- `claude --version`, `claude doctor` (install health), and `Get-Command claude -All` / `which -a claude` to find duplicate installs (npm global vs native installer).
- A cloud session (claude.ai / desktop with a device bridge) runs in a container; the user's PC is reachable only through bridge tools. Container paths are not the user's machine.

## Skills

- User skills: `~/.claude/skills/<name>/SKILL.md`. Project skills: `.claude/skills/<name>/SKILL.md`. Plugin skills come from installed plugins.
- Discovery is exactly one directory level under `skills/`. A skill at `skills/global/<name>/SKILL.md` is **not** discovered. Unknown frontmatter keys (e.g. `priority`, `always_loaded`) are ignored, not enforced.
- `name` should match the directory: lowercase, digits, single hyphens. The `description` drives triggering — include the words users actually say, in their language.
- Verify loading inside a session (ask for the skill list or invoke `/<name>`); a file on disk is not proof it loaded. Restart the session if a newly added skill does not appear.
- Account skills for Claude desktop / claude.ai are saved through the app's skill flow, not by writing files; local `~/.claude/skills` is for Claude Code.

## MCP servers

- Inspect: `claude mcp list`, `claude mcp get <name>`; inside a session, `/mcp`.
- Add: `claude mcp add --scope local|project|user <name> -- <command> [args...]` (stdio), or `--transport http <name> <url>`. `project` scope writes `.mcp.json` in the repo; `user` applies to all projects.
- States differ: configured ≠ connected ≠ tools working. "Needs authentication" is an auth step, not an install failure. Test one real tool call before reporting success.
- Desktop app local MCP servers and Claude Code MCP servers are configured separately; a server working in one does not mean it is registered in the other.
- On Windows, `npx`-launched stdio servers sometimes need `cmd /c npx ...` as the command.

## Plugins

- `claude plugin marketplace add <owner/repo>`, `claude plugin install <plugin>@<marketplace>`; check `claude plugin --help` for the installed version's subcommands.
- Plugins can run hooks and bundle MCP servers — inspect `hooks/` and `.mcp.json` before installing third-party plugins.

## Settings and permissions

- `~/.claude/settings.json` (user), `.claude/settings.json` (project, shared), `.claude/settings.local.json` (project, personal). Later/more specific scopes override.
- Permission denials are configuration, not bugs: check `permissions.allow/deny` before working around them. Do not loosen permissions without the user's consent.

## Known platform limits

- Built-in CLI computer use (`computer-use` MCP) is macOS-only. On Windows, use the Claude desktop app's computer use or a third-party desktop-automation MCP server.
