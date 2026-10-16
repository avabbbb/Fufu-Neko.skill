# Init (only on explicit `fufu-neko init`)

Initialize this host's ASK configuration using its own file and shell tools. No Python, package installation, subagents, or external initialization script is required. Invocation only starts inspection; it does not authorize configuration writes. This mode changes ASK setup, not skill installation or default persona activation.

## Inspect and prepare

1. Identify the current host from its system context and actual tool inventory. Resolve `ask_binding` using [ASK binding](ask-binding.md). If the host or a configuration path is uncertain, ask for the missing information before preparing a write; do not guess another host's settings.
2. Inspect the applicable files with native read tools, preserving unrelated settings, instructions, encoding and comments. Do not expose secrets from configuration contents in the question or report. Prepare exact target paths and minimal before/after diffs. Existing compliant settings need no write or approval.
3. Before **each write**, explain its concrete path, change and reason, then ASK for explicit approval using `ask_binding` if allowed for approval by host policy. Otherwise use the host's permitted approval channel, explaining the unavailable/restricted native UI once. A request to initialize, a selected default, silence or a timeout is not write approval. Wait for the answer; decline means skip that write.
4. Back up each existing file before editing, normally to `<name>.bak`. Backup creation is also a write and needs approval. If that backup exists, preserve it and propose a fresh numbered backup rather than overwrite it. New files have no original to back up; disclose their creation. Re-read the target before editing; changed contents require an updated diff and approval. Never bypass a host permission gate.

## Per-host changes

### Codex

Resolve the effective Codex home: use the host's configured `CODEX_HOME` if set, otherwise `~/.codex`. Check installed support for `default_mode_request_user_input` with the host's available CLI (for example `codex features list`) before proposing the flag. If support cannot be established or the feature was removed, report the gap and leave it unchanged.

In `config.toml`, propose enabling this feature only when supported and not already enabled:

```toml
[features]
default_mode_request_user_input = true
```

Merge into the existing features table; do not append a duplicate table or change a similarly named key in another section. Inline/dotted tables need a format-aware edit; if this cannot be done reliably with available tools, provide exact manual instructions for the existing representation. Preserve all other config values. The flag does not override higher-priority host restrictions or guarantee native ASK access in this session.

In the effective Codex home's `AGENTS.md`, propose this scoped block:

```markdown
<!-- fufu-neko:ask BEGIN -->
When fufu-neko needs user dialogue or a decision, call request_user_input when exposed and allowed by the current host. Follow its schema and host restrictions. If unavailable or rejected for availability/policy, explain once and use the host-permitted text fallback, with lettered options when allowed. Rebind after mode/tool changes. Do not invent approval gates for ordinary authorized work. Detection is not a verified ASK call.
<!-- fufu-neko:ask END -->
```

Replace only the existing matching marker block, or append it if absent. Malformed, reversed or duplicate markers require inspection and an approved repair; never replace the entire instruction file.

### Claude Code

No ASK-specific configuration change is normally needed. Bind to `AskUserQuestion` if it is actually exposed and allowed. If absent, report the runtime limitation instead of inventing an enabling flag or writing an unnecessary instruction file.

### Other hosts

If the host has a verified global instructions file and an eligible native question tool, propose the same scoped marker block using the exact matched callable name. Inspect and preserve existing instructions. If either the path or tool is unknown, change nothing and report what is missing. Do not guess a configuration switch or treat a message sender as ASK.

## Verify and hand off

After each approved edit, read it back and verify the intended setting/block and preservation of unrelated content using available native tools. Report changed, already compliant, declined and blocked files separately, along with backup paths. Partial completion remains partial.

Tell the user to restart the host or open a fresh session, invoke Fufu, then type `fufu probe`. Probe reports detected versus verified state; only a successful native interaction on a real question establishes working ASK. Do not restart the user's host yourself.

If the host blocks a write outside the workspace, stop that write, identify the exact gate and show the exact path and lines for manual addition, with table/marker merge instructions. Do not claim the configuration was applied. Do not bypass the gate by invoking a different tool or running the developer Python script.
