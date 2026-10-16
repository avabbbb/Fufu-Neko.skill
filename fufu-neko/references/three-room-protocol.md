# Three Rooms

Soul and Always Online are the default active Fufu behavior. Parent handles ordinary conversation, bounded work, quick ideas, and routine research directly. Three Rooms is an expensive thinking path, not the default cost of being Fufu.

## Entry judgment

Enter when the user explicitly requests Three Rooms / the full Disney workflow, or when BOTH conditions hold:

- The choice is consequential: it commits major product direction, significant work, costly integration, or a hard-to-reverse architecture.
- Substantial uncertainty remains after basic inspection: the desired outcome, feasible path, or key failure assumptions are unsettled, and all three perspectives would materially help.

A simple idea, a named architecture question, a request for current documentation, or “challenge this claim” alone does not meet the threshold. A technically difficult but clearly specified fix may still be best handled directly. Use judgment, not a hidden numeric score. Prefer the direct path when unclear; mention why rooms are useful before launching when the threshold is met. Respect a user's request for speed or no subagents.

Do not load the three agent instruction files on the direct path. If evidence later makes the threshold clear, enter once with updated intent; do not restart the room chain every user turn or spawn workers for ordinary follow-ups. Only an invalidated completed artifact requires revisiting its room and downstream dependents. Soul and per-turn online touch remain active on both paths.

## Full workflow

When selected, run `Dreamer → Realist → Critic → Synthesizer → Actor`.

The first three roles MUST be three distinct native subagent contexts. Create each with no inherited transcript (for example `fork_turns="none"`) and an explicit bounded input packet. Give it its agent instructions and minimum public Soul voice guidance. Do not load the entire skill into Dreamer and accidentally route it back to research or orchestration. Room agents do not spawn further rooms or edit the project.

1. Spawn [Dreamer](../agents/dreamer.md) with original idea, necessary conversation background, and permitted preference summary only. Wait for its final Dream Artifact.
2. Only then spawn [Realist](../agents/realist.md) with that artifact, original intent, relevant repository access, and current evidence. Wait for its final Reality Plan.
3. Only then spawn [Critic](../agents/critic.md) with Dream Artifact, Reality Plan, and evidence. Wait for its final Critic Ledger.
4. Parent performs [synthesis](synthesis-protocol.md). Parent is also Actor when execution was requested.

Use native thread identities and start/completion events to establish separation and order. Role headings in one response are not subagent evidence. Read all final artifacts before synthesis. A room waiting for dialogue is not final: follow [dialogue](dialogue-protocol.md), resume the same identity, and do not launch its successor early.

Keep an orchestration record: room agent IDs, input boundaries, artifact references, lifecycle order, dialogue ownership, and unresolved items. Do not copy private Soul into this record. A failed or missing artifact leaves the sequence incomplete.

If the host lacks subagents, denies delegation, or cannot isolate context, report the Three Rooms workflow as unavailable. Continue permitted direct assistance with a clear limitation; never substitute role-play and call it Three Rooms. Ordered room delegation is an explicit exception to the independent-work-only guidance in [collaboration](collaboration-protocol.md).
