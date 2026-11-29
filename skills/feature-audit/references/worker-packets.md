# Worker packets

Pass minimum self-contained context and artifact references, not the entire conversation
or source tree. Inline essential rules: workers may not inherit skills. Specify the
repository root, source, role, scope, tools, owned output, acceptance evidence, and stop
conditions. Keep reports in files; return at most 10 lines to the coordinator.

## Assessment lead

When a separate lead is warranted, provide the user outcome, assessed source,
instructions, modes, design references, runtime placement, run directory, available
routes and capacity. Ask which work the coordinator can finish without another agent.

Request a journey map, coverage units, bounded assignments with integration ownership,
wave reconciliation, synthesis, adjudication, and coherent burndown grouping (`group:<cohort>`
and file-scope `lane:<repo-lane>` labels plus dependencies). Return plan/decision paths and only
decisions requiring coordination. Let the coordinator dispatch if nested delegation is
unavailable; never launch duplicate teams from both roles.

## Investigator

```text
Role: investigate and report; no product edits, Beads writes, or shared-file overwrites.
Repository/source: <root, commit, snapshot/dirty-state details>
Objective and intent: <feature, journey, established requirements>
Instructions: <applicable paths and current task overrides>
Scope: <coverage IDs, initial files/modules, lens, transitions>
Dependencies: <known callers/services; trace more as needed and record expansion>
Out of scope: <unrelated features, implementation, release>
Evidence: <design/source/runtime references>
Checks: <rule at risk, ordinary control, targeted challenge, final observable outcome>
Coverage: <what the current assertions prove and what could fail while they pass>
Write only: <unique candidate/report destination>
Return: defect candidates and supported improvement opportunities, coverage, evidence paths, blockers.
Escalate: changed baseline, unavailable tools/authority, or important unowned dependency.
Do not invent findings or optimize for bug count. Label hypotheses separately.
```

For UI workers, add local host/device, session ownership, fixture, source/build,
viewports, scenarios, screenshot/recording destination, and design intent. Require
observed rendering and actual interactions on the authorized target. Capture friction on the
successful path, a concrete change, and a way to check its benefit.

## Independent verifier

```text
Role: fresh verifier; you did not discover these candidates.
Repository/source: <same immutable baseline>
Candidates: <IDs, record paths, triggers, code/runtime evidence>
Requirements: <documented intent and labeled assumptions>
Scope: <candidate IDs and dependencies>
Write only: <unique verdict destination>
Attempt to disprove each claim. Trace code and inspect safeguards. Run a focused
discriminating check/reproduction when source alone cannot establish the defect.
Return per ID: confirmed/rejected/unresolved, reasoning, source references,
actual checks/outcomes, user impact, alternative explanation tested, missing facts, and evidence paths.
Do not treat confidence, reputation, or majority agreement as proof.
Do not change product code or file beads. Stop if source identity changes.
```

Provide claims and raw evidence without prescribing a verdict. The verifier must
establish the conclusion independently even when reading the candidate's reasoning.

## Requested logging or fix

Provide the verified claim/bead, assessed source and implementation base, exact owned
files, scope, acceptance check, logging/privacy conventions, destination branch, normal
review/check requirements, and existing delivery authority. Use disjoint file ownership
or isolated worktrees for concurrent writers according to repo policy. Return changed
files, actual commands/outcomes, and residual risks. Implementation does not prove shipment.
