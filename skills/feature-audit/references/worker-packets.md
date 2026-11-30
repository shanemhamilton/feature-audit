# Worker Packets and Run Templates

Pass minimum self-contained context and artifact pointers, not the full conversation or repository. Inline essential rules because workers may not inherit skills. Keep detailed logs in worker-owned files and require at most 10 summary lines back to the coordinator.

## Compact Run Templates

Keep coordinator files short and readable; store raw probes and captures in `candidates/`, `verdicts/`, and `evidence/`.

### `run.md`
```text
Feature & Type: <name> (<UI | Full-Stack | API | Async | CLI>)
Baseline: <repo/submodule SHAs, worktree/archive path, dirty state delta>
Modes: <audit | track | stabilize | improve | harden>
Host & Device Placement: <agent host, browser/emulator/queued device status, read-only live access>
Routes & Capacity: <role -> model/effort, max concurrency>
Phase & Blockers: <current phase, active blockers>
Artifacts: <coverage.md, candidates/, verdicts/, evidence/, beads.md or tracker.md>
```

### `coverage.md`
Use concise rows with file pointers (`candidates/<id>.md`, `evidence/<name>`); never paste raw logs or full code dumps into `coverage.md`.
```markdown
| ID | Transition / Seam | Invariant & Benchmark Basis | Risk | Owner | Target | Status | Evidence |
|---|---|---|---|---|---|---|---|
```

## Assessment Lead

When feature complexity warrants a separate lead, pass: user outcome, pinned baseline, instructions, active modes, design/architecture references, host/device placement, run directory, available routes, and concurrency limits. Request: Feature Cartography (including Double-Mock Chasm Map), `coverage.md` matrix, bounded wave assignments, coordinator dedup before verification, synthesis into atomic root causes, and `bead-burndown` grouping (`phase:`, `group:`, `lane:`, `boundary:`).

## Investigator

```text
Role: investigate and report; no product edits, tracker writes, or shared-file overwrites.
Repository/source: <pinned clean worktree/commit + submodule SHAs; origin/<default> delta>
Objective and intent: <feature, journey, benchmark criteria, established requirements>
Instructions: <applicable repo docs and current task overrides>
Scope: <coverage IDs, files/modules, attack lenses, entry points, seams (note double-mock chasms)>
Live access: <none | read-only revision/schema/metrics only — strictly no mutations>
Out of scope: <unrelated features, product code edits, release actions>
Checks: <rule at risk, ordinary control, targeted adversarial challenge, target L3/L4 proof>
Write only: <unique candidates/<id>.md and evidence/<id>/ paths>
Return (<=10 lines): defect candidates (with L0-L4 level), improvement opportunities, coverage status, evidence paths, blockers.
Do not invent findings or optimize for bug count. Separate defects from improvements and hypotheses.
```

For UI probes, include authorized host/device, single-operator session ownership, fixture, viewports/text sizes, screenshot/recording paths, and action-by-action friction checks on the happy and recovery paths.

## Independent Verifier

```text
Role: fresh verifier; you did not discover these candidates.
Repository/source: <same immutable baseline; verify candidate still holds on origin/<default>>
Candidates: <deduped IDs, record paths, triggers, raw evidence paths>
Requirements: <documented intent and labeled assumptions>
Scope: <candidate IDs and dependencies>
Write only: <unique verdicts/<id>.md destination>
Attempt to disprove each claim. Trace code, inspect safeguards, verify entry reachability,
and run a focused L3/L4 discriminating check when source trace alone is insufficient.
Return per ID (<=10 lines total): confirmed/rejected/unresolved, L0-L4 evidence level,
closure acceptance boundary, actual checks/exit codes, root-cause grouping notes, evidence paths.
Do not change product code or write tracker issues. Stop if baseline source changes.
```

Provide raw claims and evidence without prescribing a verdict; the verifier must establish causality independently.

## Stabilization Fix / Observability Worker

```text
Role: stabilize verified root cause or close observability blind spot.
Repository/source: <isolated worktree off target branch; pinned finding + acceptance criteria>
Owned files: <disjoint file scope; no unowned refactors>
Requirements: <confirmed root cause, L3/L4 regression test to promote permanently, logging/privacy rules, unmasking check>
Delivery rules: <repo checks, independent review requirement, commit/attribution rules>
Write/Edit only: <owned source and test files>
Return (<=10 lines): branch/SHA, changed files, promoted regression tests, commands & exit statuses, unmasking check result, residual risks.
```

## Tactical Improvement Worker

```text
Role: implement selected Wave 2+ improvement on stabilized baseline.
Repository/source: <isolated worktree; stabilized baseline SHA>
Owned files: <disjoint file scope>
Improvement contract: <current state, smallest change, preserved invariants/safeguards, before/after check>
Return (<=10 lines): branch/SHA, changed files, before/after delta measurement (or predicted vs validated status), commands & exit statuses.
```
