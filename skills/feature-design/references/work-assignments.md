# Assigning design work

Use the active harness's authorized subscriptions, available tools, and project routing rules. Honor explicit model, effort, and staffing choices. Resolve model availability at run time. The coordinator keeps UX direction, the Polish-vs-Overhaul call, tradeoffs, and readiness synthesis.

## Feature-size staffing matrix

| Scope | Default staffing | When to scale up or down |
| --- | --- | --- |
| **Narrow polish / copy / `critique`** | Coordinator only (0 subagents) | Add 1 fresh verifier only when the decision carries high harm or conflicting evidence |
| **Single-flow redesign** | Coordinator + 1–2 bounded workers (e.g., Excavator or Precedent Researcher) + 1 batched verifier if high-harm/structural | Keep live rendering/inspection on one operator; skip assignments that cannot observe new evidence |
| **Broad multi-screen overhaul** | Coordinator + disjoint surface/state workers (<=4 concurrent) + isolated Design Explorer(s) + batched independent verifier | Open another round only for a named evidence gap that could change a decision |

## Role routing table

| Role | Efficient route | Evidence to return |
| --- | --- | --- |
| **UX Surface & State Excavator** | Routine subscription model, medium effort (higher effort for complex multi-surface state maps) | Entry points, screen/state matrix, design-system drift, implemented vs. stated gaps, and any Upstream Stability Blockers |
| **Live Experience & Rendering Inspector** | One operator with browser/device queue access; vision-capable model for appearance judgments | Target-size captures, viewport/Dynamic Type/focus/error observations, redactions applied, and action-by-action friction notes |
| **Precedent Researcher** | Routine subscription model, medium effort | Exact source/screen links, what differs here, and one observable check derived before sketching |
| **Design Explorer / Prototyper** | Capable design/UI worker on its own isolated scratch artifact | Concrete alternative(s) or annotated revision settling a named fork, plus tradeoffs accepted |
| **Fresh Independent UX & Readiness Verifier** | Fresh verifier (never author/claimant); configured review tier or stronger authorized route for high-harm/structural/conflicting claims | What they tried to disprove, starting state/action/observation, and `Ready for implementation` / `Revise` / `Evidence needed` support |

## Compact run templates

Store raw captures, frames, and worker notes in `evidence/` or worker files; keep coordinator files concise and pointer-based.

### `run.md`
```text
Feature & Mode: <name> (<design | critique | track | implement>)
Baseline: <repo/build/SHAs, origin delta, upstream feature-audit handoff path>
Placement & Routes: <browser/device queue, role -> model/effort>
Treatment Call: <Keep | Targeted Polish | Structural Overhaul | Greenfield>
Phase & Blockers: <current stage, Upstream Stability Blockers -> feature-audit>
Artifacts: <ux-audit.md, direction.md, verification.md, evidence/>
```

### `ux-audit.md`
```markdown
| ID | Surface / State | Lens | Classification | Impact | Evidence / Gap |
|---|---|---|---|---|---|
```

## Worker packets

Pass minimum self-contained context and pointers (workers may not inherit skills). Enforce file-owned writes, zero production code edits, and **<=10-line summary returns** to the coordinator.

```text
Role: <UX Excavator | Live Inspector | Precedent Researcher | Design Explorer>
Baseline & Constraints: <repo/commit/captures, design system docs, upstream feature-audit handoff, product constraints>
Question & Scope: <exact surface, state, lens, or fork; out-of-scope boundaries>
Allowed Tools & Placement: <browser/device queue ownership, redaction rule, read-only rule on live systems>
Write Only: <unique output file / isolated scratch prototype path>
Return (<=10 lines): <observed findings/precedents/options, Upstream Stability Blockers, missing evidence gaps, artifact paths>
```

For **Fresh Independent Verification**, provide the task, constraints, identifiable artifact revision (pair editable links with a frozen capture), and claims **without prescribing a verdict**:

```text
Role: fresh independent UX & readiness verifier; you neither authored the design nor originated these claims.
Revision & Constraints: <frozen artifact/prototype revision, user goal, product constraints, benchmark check>
Batch to Check: <related consequential decisions and claims to try to disprove>
Write Only: <unique verification/<id>.md path>
Return (<=10 lines): <per-decision attempt to disprove, action & observed outcome, contradicted vs. supported vs. unresolved, missing evidence>
```

## Accountability and substitution rules

- Never dispatch an assignment whose required artifact is unavailable (e.g., do not ask a static-frame reader to verify runtime keyboard focus — mark the gap `Evidence needed`).
- If a worker stalls or a route is unavailable, hand the reduced question and contrary evidence to the next authorized route and record the substitution and reason.
- Never fall back to paid API overages, and never count author self-review as independent verification. Report only agents, models, and tools actually used.
