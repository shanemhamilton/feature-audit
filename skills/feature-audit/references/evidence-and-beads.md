# Evidence and beads

## Candidate and verdict records

For each candidate, record ID, coverage IDs, source commit/snapshot, title/lens/journey,
preconditions and trigger, expected/actual behavior, requirement/design source, user
impact, file/symbol/line references, source trace or runtime evidence, a discriminating
check, unresolved facts, discovering worker, and possible duplicate root causes.
Keep proposed fixes separate from evidence and do not give unresolved hypotheses a
definitive severity.

For each verdict, record candidate/verifier IDs, source, disposition, reasoning,
actual checks/outcomes, evidence paths, and uncertainty. Retain rejected candidates.

- `confirmed`: a complete source trace or observed reproduction establishes the trigger
  and defect. Static confirmation does not mean the scenario was executed.
- `rejected`: a concrete safeguard or contrary observation disproves the claimed trigger or effect under its stated conditions.
- `unresolved`: a specific missing fact prevents confirmation or rejection.

Separate setup/environment failures from product defects. Runtime evidence includes
host/device/OS, build/source, viewport/text scaling where relevant, fixture type,
steps, and observed result. Record exit status for commands, not invented GUI statuses.

Ground UX defects in observed usability/accessibility failures or established design
requirements. Label subjective polish as enhancements. Capture screenshots and interaction
steps for rendered/behavioral claims. State when source-only findings lack UI confirmation.
Measure performance with durations, resource readings, or profiles; a suspicious call
alone does not prove a slowdown.

## Severity

Use the project's scale. Otherwise: P0 critical widespread loss/failure; P1 blocked core
journey or serious wrong results; P2 meaningful recoverable defect; P3 minor confirmed
usability defect. Explain impact and likelihood. Do not inflate logging gaps or visual nits.

## Beads

Discover the existing workspace and supported CLI from instructions/configuration and
`bd --help` as needed. Do not guess flags. Search relevant open/in-progress and closed
issues. Match root cause/journey, not title alone. Preserve existing ownership/status;
update matches and link dependencies with supported operations.

Use this issue contract:

```text
Title: <user-visible defect>
Priority: <project scale; impact and likelihood>
Labels and coherent groups: <feature:<slug>, audit:<slug>-<date>, group:<cohort>, lane:<repo-lane>, app:<surface>, boundary:<boundary>>
Feature/journey: <affected path>
Assessed source: <commit and snapshot>
Preconditions/trigger: <repro steps or exact static trigger>
Expected / actual: <behavior and requirement source>
Evidence and cause: <source references and durable artifacts>
Independent verification: <verifier, disposition, checks and actual outcomes>
Fix direction: <bounded recommendation, not an unproven prescribed patch>
Acceptance criteria: <observable regression scenario and expected result>
Related work: <parent audit bead, relevant peers (related), prerequisites (blocks), duplicates, candidate/coverage IDs>
```

### Coherent grouping for `bead-burndown`

Group confirmed issues into coherent cohorts based on shared repository, subsystem, and
overlapping target files so `bead-burndown` can batch or sequence overlapping work without
re-triaging from scratch:

- Apply shared run and feature labels (`feature:<slug>`, `feature-audit`, `audit:<slug>-<date>`)
  to the parent audit bead and every confirmed bug bead.
- Assign each bead at least one coherent subsystem/journey group label (`group:<cohort>`)
  and one disjoint file-scope execution lane label (`lane:<repo-lane>`, plus `app:<surface>`
  and `boundary:<boundary>`).
- Link each bug to the audit parent with `discovered-from`. A group label records
  shared membership once per issue. Add a `related` edge for a specific useful
  connection, and `bd link <dependent> <prerequisite> --type blocks` for a true
  implementation dependency.

For static confirmation, include the trace without pretending to have runtime steps.
Put essential reproduction facts directly in the bead and retain necessary artifacts
in the project's durable store. Avoid reliance on disappearing scratch paths. Redact
sensitive data without destroying the facts needed to assess the claim.

When filing findings, reuse the matching parent audit bead or create it in the
existing workspace. After a timeout or partial write, look up the parent, issue and
edges before retrying. Check the stored acceptance criteria, labels, and direction
of each prerequisite. Record verified IDs and missing writes in `beads.md`. In
report-only mode return the issue records directly. Close a newly created tracking
parent when its audit work is complete, following the tracker's lifecycle. Preserve
the ownership and lifecycle of pre-existing parent issues.
