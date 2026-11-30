# problem-solver

A cross-platform **Agent Skill** (`agentskills.io`) for diagnosing and fixing command, build, tool, environment, dependency, MCP, and configuration failures blocking a task — verifying the repair and resuming the original task across **Claude Code**, **Antigravity (AGY)**, **Codex CLI**, **Gemini CLI**, and **OpenCode**.

給 AI 編碼代理使用的跨平台故障排除與修復技能：面對指令報錯、建置失敗、套件裝不起來、環境或 MCP 設定問題時，先識別實際主機與環境、蒐集最小證據、提出最小可回復修正並驗證原任務確實恢復，不亂裝重複工具、不覆蓋未提交改動、不捏造驗證結果。

## Features

- **Host-Aware Troubleshooting:** Explicitly identifies the active host (Claude Code / Claude desktop, Antigravity / AGY, Codex CLI, OpenCode), OS, shell (PowerShell 5.1 / pwsh 7 / cmd / Git Bash / WSL), versions, and permissions before making any change.
- **Disciplined 6-Step Repair Loop:** Diagnose → Find a solution → Evaluate candidates → Repair/install only when required → Verify (availability, original failure, task recovery) → Report concisely.
- **Built-In Safety & Rollback Limits:** Defaults to a maximum of 3 distinct repair hypotheses per failure, preserves uncommitted user changes, treats search results and third-party skills as untrusted data, and never leaks secrets or bypasses permission boundaries.
- **Host-Specific References & Behavioral Acceptance Specs:** Includes focused guides for Claude Code, Antigravity (AGY), and OpenCode, plus 16 behavioral acceptance scenarios (`T01`–`T16`) for evaluation.

## Installation

### Windows (PowerShell 5.1 / 7)

```powershell
git clone https://github.com/stevenke1981/problem-solver
cd problem-solver
pwsh -NoProfile -File scripts\install.ps1 -Agent all -DryRun
pwsh -NoProfile -File scripts\install.ps1 -Agent all
```

### macOS / Linux (Bash)

```bash
git clone https://github.com/stevenke1981/problem-solver
cd problem-solver
bash scripts/install.sh --agent all --dry-run
bash scripts/install.sh --agent all
```

### Install Targets

| Agent | Flag value | Target directory | Included in `all` |
|---|---|---|---|
| Claude Code | `claude` | `~/.claude/skills/problem-solver` | Yes |
| Codex | `codex` | `~/.codex/skills/problem-solver` | Yes |
| Antigravity (AGY) | `agy` | `~/.gemini/config/skills/problem-solver` | Yes |
| Gemini CLI / Shared Standard | `agents` | `~/.agents/skills/problem-solver` | Yes |
| OpenCode | `opencode` | `~/.config/opencode/skills/problem-solver` | Optional (`-Agent opencode`) |

- Pass a comma-separated list (for example `-Agent agy,claude,opencode` or `--agent agy,opencode`) to install selectively.
- Existing non-git installations are automatically backed up outside every skills directory (`~/.agents/skill-backups/`) before replacement, and every installed file is SHA-256 verified.
- Start a new agent session after installing.

## Usage

Triggers automatically when you ask for troubleshooting or hit a technical blocker, or invoke explicitly (`/problem-solver`, `$problem-solver`, `@problem-solver`):

- 「這個 build 一直報錯，幫我查原因並修好後繼續完成原任務」
- `"This MCP server is configured but failing to connect — diagnose, fix, and verify it works"`
- `"Command not found after installing on Windows; check PATH and environment before reinstalling"`

## Repository Structure

```text
SKILL.md                            Core host-neutral diagnosis, repair & verification workflow
agents/openai.yaml                  Codex interface metadata
references/antigravity.md           Antigravity (AGY) discovery, precedence & MCP notes
references/claude-code.md           Claude Code / Claude desktop installation & config notes
references/opencode.md              OpenCode V1/V2 skill & plugin differences
references/acceptance-tests.md      Behavioral acceptance test specifications (T01-T16)
scripts/install.ps1                 Windows installer with backup & SHA-256 verification
scripts/install.sh                  macOS/Linux installer with backup & SHA-256 verification
tests/run_tests.py                  Offline package & installer test suite
```

## Testing

```bash
python -B tests/run_tests.py
```

Note: `tests/run_tests.py` validates package structure, links, metadata, and cross-platform installers in isolated temporary directories. Behavioral agent scenarios in `references/acceptance-tests.md` (`T01`–`T16`) are evaluated separately against live agent hosts.

## License

[MIT](LICENSE)
