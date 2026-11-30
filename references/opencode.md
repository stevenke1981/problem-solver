# OpenCode — Version and Installation Differences

Documentation checked on **2026-10-09**. This is an installation reference, not a test record from the user's machine. Prefer the target host's actual version and help output. Read this reference **only when working with OpenCode**.

## Identify the version before changing configuration

On the actual target host, check the executable's origin, `opencode --version`, and `opencode --help`. If plugin support appears in top-level help, also read `opencode plugin --help`. Distinguish the remote server from the local CLI. Do not edit settings before establishing the relevant version.

## Skill ID and metadata

In V2, the skill ID is derived from its path and frontmatter `name` is a display name. Thus `name: Problem Solver` is **not inherently a syntax error in V2**. [S1]

For portability, this package uses `problem-solver/SKILL.md` with `name: problem-solver`. Lowercase letters, digits, single hyphens, and matching name/directory conform to the Agent Skills specification and V1 documentation. [S2][S3]

Project-level skill: `.opencode/skills/problem-solver/SKILL.md`. User-global skill: `~/.config/opencode/skills/problem-solver/SKILL.md`. Do not install conflicting copies of the same ID without checking resolution order. In V2, project or later-loaded sources may shadow global definitions. [S1]

V2 advertises metadata for discoverable skills and allows the model to load by ID; the user may also invoke `@problem-solver`. **This is not a background monitor guaranteed to catch all failures.** Read supporting files as required. [S1]

## Plugins: do not mix V2 and V1

| Item | V2 documentation | V1 documentation |
| --- | --- | --- |
| Configuration array | `plugins` | `plugin` |
| Documented CLI installation shape | `opencode plugin add <package>@<version>` | `opencode plugin <module>`; verify with actual help |
| Scope considerations | The V2 plugin management CLI manages global packages; evaluate project configuration when scope must remain project-local. | Current V1 CLI docs additionally mention `--global`; verify on older versions. |

These are syntax patterns, **not complete executable installation commands**. Substitute only a confirmed real package and compatible version. Do not use `opencode plugin install` unless supported by actual help. [S4][S5][S6]

For project-local npm plugins in V2, add a pinned version to the existing `plugins` array in `opencode.json(c)` while preserving all existing entries and settings. V2 allows exact npm versions and pinned full Git commits; do not automatically switch every dependency to `latest`. [S4]

The documented V2 management command is `opencode plugin list`; first determine which scope it lists, then verify what actually loads in the server/project and test its behavior. A CLI-only plugin has its own `cli.json` and is not equivalent to a server plugin. [S4]

Watched V2 configuration may reload automatically; dependencies outside its watched scope may still require a restart. Neither “always restart” nor “always immediately effective” is safe to assume across versions. [S4]

## Minimal complete skill installation procedure

Confirm target and existing content → stage outside automatic load paths → verify version and provenance → include required support files → back up affected content → write the full directory → read it back → verify actual loading → rerun the original task's acceptance criteria.

This is the recommended procedure for this package. A host may auto-load skills or execute plugins, so never place uninspected third-party content directly into auto-discovery directories.

`Invoke-WebRequest -OutFile` writes an HTTP response to a specified file; it is **not** a complete skill installer. [S7] Also check the parent directory, response body, empty or HTML output, UTF-8, dependencies, and name collisions. A failed installation must not leave a partially populated directory that could be auto-loaded.

## Sources checked for this document

[S1] OpenCode V2 Skills: `https://opencode.ai/v2/docs/skills`

[S2] Agent Skills Specification: `https://agentskills.io/specification`

[S3] OpenCode V1 Agent Skills: `https://opencode.ai/docs/skills/`

[S4] OpenCode V2 Plugins (configuration and management): `https://opencode.ai/v2/docs/plugins`

[S5] OpenCode V1 Plugins: `https://opencode.ai/docs/plugins/`

[S6] OpenCode V1 CLI (plugin section): `https://opencode.ai/docs/cli/`

[S7] Microsoft Invoke-WebRequest: `https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/invoke-webrequest?view=powershell-7.5`
