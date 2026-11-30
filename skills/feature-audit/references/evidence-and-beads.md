# Evidence, Verification, and Atomic Tracking

## 1. The 5-Tier Evidence Ladder (`L0`–`L4`)

Record the highest achieved evidence level for every candidate, verdict, and filed issue. Never equate an `L2` mocked test with real end-to-end proof.

| Level | Proof type | What it establishes | Rules & limits |
|---|---|---|---|
| **L0** | Hypothesis / Suspicion | Plausible risk or code smell only | **Never** file as a confirmed bug or assign definitive severity; resolve via `L1`–`L4` or list under Unresolved Risks. |
| **L1** | Complete Static Trace | Full entry-to-effect path across callers, guards, and consumers | Sufficient for confirmation **only** when the source path unambiguously establishes trigger and effect. Never pretend static trace is runtime execution. |
| **L2** | Single-Layer Unit / Mock Control | Function/class behavior under test doubles | Must declare mocked boundaries. Cannot prove cross-boundary wire parity, timeouts, permissions, or UI rendering. |
| **L3** | Cross-Boundary Contract / Replay Fixture | Unmodified producer output -> unmodified consumer parser/reducer, DB/storage emulator, or deterministic replay harness | **Preferred host proof** when `L4` runtime is unavailable or slow. Closes double-mock chasms cleanly. |
| **L4** | Live Target Runtime | Real browser, queued simulator/device, staging/local service, or read-only live observation | Required for visual layout, focus/VoiceOver, hardware camera/permissions, real timing, and final `device`/`release` closure. |

## 2. Candidate and Verdict Records

- **Candidates:** Record ID, coverage IDs, source commit/snapshot, title/lens/journey, preconditions and trigger, expected/actual behavior, requirement/design source, user impact, file/symbol/line references, evidence level + trace/runtime artifacts, a discriminating check, unresolved facts, discovering worker, and possible duplicate root causes. Keep proposed fixes separate from evidence.
- **Verdicts:** Record candidate/verifier IDs, source commit/snapshot, disposition, achieved evidence level (`L0`–`L4`), required closure acceptance boundary (`source`, `ci`, `simulator`, `device`, `release`, `production`), reasoning, exact commands and exit statuses, evidence paths, and remaining uncertainty. Retain rejected candidates.
  - `confirmed`: complete `L1` trace or `L3`/`L4` reproduction establishes trigger and defect.
  - `rejected`: concrete safeguard or contrary observation disproves the claimed trigger/effect under stated conditions.
  - `unresolved`: a specific missing fact prevents confirmation or rejection.
- **Grounding rules:** Separate setup/environment failures from product defects. Record host/device/OS, build/source, viewport/text scaling, fixture type, steps, and observed result for runtime evidence. Ground UX defects in observed usability/accessibility failures or established design requirements (subjective polish is an enhancement). Measure performance with durations, counts, or profiles.

## 3. Severity Scale

Use the project's scale when defined; otherwise:
- `P0`: Critical widespread loss, security/privacy breach, or severe safety failure.
- `P1`: Blocked core journey, silent data/result loss, or serious wrong results.
- `P2`: Meaningful recoverable defect or degraded reliability/contract parity.
- `P3`: Minor confirmed usability or edge-case defect.

Explain impact and likelihood. Never inflate logging blind spots or visual nits into P0/P1 unless they conceal or cause P0/P1 harm.

## 4. Atomic Tracking & Beads Contract

### Root-Cause Atomicity & Pre-Filing Gate

- **One issue = one cohesive root cause or indivisible contract fix.** Never bundle unrelated bugs across separate subsystems or files into a single grab-bag mega-issue just because they share a feature or lens. Use `group:<cohort>` labels and `blocks` edges to coordinate related issues instead.
- **Pre-Filing Gate:** Before creating any issue, verify against `origin/<default>` (so stale-checkout bugs are not filed) and search open/in-progress/closed issues by root cause/journey (not title alone). Preserve existing ownership/status; update matching open issues or link duplicates rather than creating noise.

### Tracker Adaptation

- **When `.beads/` exists (and filing is enabled):** Discover workspace rules with `bd --help` / repo instructions (do not guess flags). Coordinator owns all `bd` writes.
- **When Beads is unavailable:** If another tracker is explicitly configured/requested (e.g., GitHub Issues, Linear), adapt the contract below to it; otherwise emit complete issue records in `tracker.md` and mark filing skipped/blocked cleanly. Never initialize a replacement tracker unasked.

### Issue Contract

```text
Title: <user-visible defect or blind spot>
Phase: <stabilize (Wave 0|1) | improve (Wave 2)>
Priority: <project scale; impact and likelihood>
Evidence level: <L1|L2|L3|L4>
Acceptance boundary: <source | ci | simulator | device | release | production>
Labels and coherent groups: <feature:<slug>, feature-audit, audit:<slug>-<date>, phase:<stabilize|improve>, group:<cohort>, lane:<repo-lane>, app:<surface>, boundary:<boundary>>
Feature/journey: <affected path>
Assessed source: <commit and snapshot>
Preconditions/trigger: <repro steps or exact static trigger>
Expected / actual: <behavior and requirement source>
Evidence and cause: <source references and durable artifacts>
Independent verification: <verifier, disposition, checks and actual outcomes>
Fix direction: <bounded recommendation, not an unproven prescribed patch>
Acceptance criteria: <observable regression scenario and expected result>
Related work: <parent audit bead, related peers, prerequisites (blocks), duplicates, candidate/coverage IDs>
```

### Coherent Grouping for `bead-burndown`

- Apply shared run/feature labels (`feature:<slug>`, `feature-audit`, `audit:<slug>-<date>`) to the parent audit bead and every confirmed bug bead.
- Assign each bead `phase:<stabilize|improve>`, at least one subsystem/journey cohort (`group:<cohort>`), one disjoint file-scope execution lane (`lane:<repo-lane>`), `app:<surface>`, and `boundary:<boundary>` matching its Closure Acceptance Boundary.
- Link each child issue to the parent audit bead via `discovered-from`, add `related` for shared context, and add `bd link <dependent> <prerequisite> --type blocks` for true implementation prerequisites.
- Retain durable evidence inside the repository or bead body rather than referencing disappearing scratch screenshots. Redact sensitive data while keeping reproduction facts intact. Read back created/updated IDs and record verified state in `beads.md`. Close a newly created tracking parent once audit work completes (preserving ownership of pre-existing parents).
