# Shared installation and default activation

Installation makes a skill discoverable; bootstrap instructions make applying it the session default. A skill description alone cannot guarantee activation.

For ASK initialization, explicitly invoke `fufu-neko init` and load [initialization](init.md). The agent uses native host tools, asks before each proposed write, preserves backups and verifies the result. No user-side Python is required. Resolve live ASK through [ASK binding](ask-binding.md); `fufu probe` reports detected versus verified status without changing configuration.

## One maintained package

Codex's documented user skill directory is `~/.agents/skills`. OMP 18.2.1's installed `discovery/agents.ts` provider also scans `.agents/skills` in the user home and project ancestors. Keep one `fufu-neko` directory there, or link that directory to the canonical package in a local checkout. Link the package containing SKILL.md, not the repository parent.

On Windows a directory junction can provide that mapping without keeping copied versions. Before replacing an existing installation, inspect its contents and preserve it in a backup outside all skill-scanning directories. Do not put a backup with its own SKILL.md beside installed skills. Preserve unrelated skills and host configuration. Additional host-specific mappings are needed only for hosts that do not scan the shared directory.

If multiple Fufu copies are found in configured host directories, inspect which one the host selects; consolidate or point those entries to the same package. Do not assume edits to a checkout update a copied installation. Start a fresh session or use the host's supported resource reload, then inspect the selected skill path and current description.

## Default on selected projects

Add [the bootstrap block](../assets/fufu-bootstrap.template.md) to the project's `AGENTS.md`, preserving its existing instructions. Both Codex and OMP support project AGENTS.md context; filename case can matter on other platforms. A reference must instruct the agent to read and apply the skill, not merely mention its name. Include an explicit path if the host's skill catalog cannot resolve it.

Prefer project-level activation when the user wants Fufu only for selected agents/projects. A custom worker's agent.md governs that worker only when the host actually loads it; it does not establish Parent activation. For all Codex projects, use the active Codex user AGENTS.md location (normally `~/.codex/AGENTS.md`, or the configured Codex home). For OMP, use its native/shared user instruction layer; `.agents/AGENTS.md` is supported by its installed agents provider. Do not assume OMP imports Codex user configuration: its Codex provider is separately gated.

## Low overhead default

Bootstrap loads Soul and the online/dialogue basics. Ordinary turns use Parent directly. Room instructions and subagents are conditional on [Three Rooms entry judgment](three-room-protocol.md). A lightweight network touch still adds tool latency; it is contact, not a forced multi-round investigation. Deep research is proportional to the decision.

## Evidence

- [Official Codex customization](https://learn.chatgpt.com/docs/customization/overview#skills): shared skill directory, project/global instructions, explicit and implicit selection.
- [OMP agents discovery source](https://github.com/can1357/oh-my-pi/blob/main/packages/coding-agent/src/discovery/agents.ts): shared paths and AGENTS.md provider. Local installation was inspected at version 18.2.1; verify effective source toggles in the target session.

Directory/source inspection establishes compatibility, not successful model activation. Accept installation only after a fresh target-host session reads the intended package; validate network attempts and direct-versus-room routing from tool events.
