# Choosing Models, Agents, and Staffing

Resolve model IDs, effort levels, subscription access, tool permissions, and capacity in the active harness using current user and repository routing rules. Give each assignment to the least expensive available route capable of answering its question (for example, routine subscription models such as Codex Luna, Claude Haiku 5.5+, or Gemini Flash at medium effort for bounded traces), and keep synthesis and architecture in an already-capable coordinator.

## Feature-Size Staffing Matrix

Size the run to real risk and seam count — never spawn fixed large swarms out of habit:

| Audit profile | Typical staffing | When to scale up or down |
|---|---|---|
| **Narrow / single-module** | Coordinator only (0 investigators), 1 fresh verifier only if a defect candidate emerges | Zero subagents is ideal when one session can map, run `L3`/`L4` checks, and confirm clean coverage. |
| **Standard cross-layer feature** | Coordinator + 2–5 seam-aligned investigators + 1–2 batched verifiers | Bundle lenses that share files or fixtures into one worker; separate backend, client, and UI/runtime owners. |
| **Broad / multi-repo feature** | Coordinator (+ optional Lead) + phased waves (<=4–5 concurrent workers), Coordinator Dedup Gate, batched verifiers by subsystem | Open a new wave only for a named coverage gap or unmasking re-walk after stabilization. |

## Role Routing Table

| Work | Default route | When to change route |
|---|---|---|
| Inventory, archaeology, existing tests, tracker lookup, timing, dedup gate | Coordinator using search, scripts, or existing tools | Delegate bounded extraction only when it saves material context or elapsed time. |
| Feature Cartography, synthesis, stabilization/improvement prioritization | Coordinator acts as assessment lead | Delegate one Lead when cross-system decisions exceed context budget. |
| Bounded investigation & `L3` seam fixtures | Routine subscription model, medium effort | Raise effort for harder bounded traces; escalate unresolved ambiguity, high-risk security/payments/data contracts, or repeated failures to a stronger model. |
| Interaction, rendering & `L4` device runs | One operator per mutable session; vision-capable model for visual judgments | Run `L3` host contract/replay fixtures locally; route simulator/emulator/device checks only through the project's authorized device queue. |
| Independent verification | Fresh verifier, batched by shared baseline/files | Use a stronger reviewer for ambiguous causality, cross-system contracts, P0/P1 findings, or conflicting evidence. |
| Stabilization fixes & tactical improvements | Routine model in isolated worktree (stronger model for high-risk contracts), followed by repo's independent review | Always verify the exact commit SHA with a fresh reviewer before merging. |

## Harness & Accountability Rules

- Use native subagents or subscription-authenticated CLIs (`codex`, `claude`, `agl`) per the active harness. Never fall back to metered API usage or overages.
- If a route is unavailable, record the substitution and reason in `run.md`. If no independent verifier is available, continue mapping and mark affected candidates `unresolved` — never treat a second pass by the discoverer as independent.
- Before dispatch, specify the exact question, baseline, existing evidence, output file, and stop condition. If a worker stalls, hand the next capable route the reduced question and contrary evidence rather than restarting from scratch.
- Record actual invocations by role, model, and effort, plus any escalation reasons. Report measured token/cost data only when supplied by the harness.
