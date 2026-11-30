---
name: feature-audit
description: Dig into any existing feature end to end to root out defects, stabilize the baseline, and then improve user experience, reliability, performance, and simplicity. Maps real boundaries and test gaps, benchmarks against public standards, independently verifies findings, and delivers a stabilization-first roadmap or applies requested changes.
---

# Feature Audit

Point this skill at any existing feature (UI app, full-stack flow, API/service, async worker/pipeline, or CLI/SDK). Work in four stages: **Map & Benchmark -> Probe & Independently Verify -> Stabilize First -> Improve Second**. Never treat mocked unit tests, stale local checkouts, or attractive screenshots as proof that a feature works.

## Defaults, modes, and references

- **Modes:**
  - `audit`: full discovery, independent verification, and a prioritized Stabilize-then-Improve roadmap (read-only).
  - `track` (alias `file-beads`): auto-enabled when a repository tracker such as `.beads/` exists and report-only was not requested; files atomic confirmed defects. Without a supported tracker, emits ready-to-file issue records without initializing a replacement tracker.
  - `stabilize` (opt-in; aliases `fix`, `improve-logging`): fix confirmed stability/safety/contract defects, close observability blind spots, promote audit fixtures into permanent regression guards, and re-walk newly unmasked paths until the Stabilization Exit Gate passes.
  - `improve` (opt-in): verify or establish a stable baseline, then implement tactical improvements with before/after task delta proof, or emit a Design Handoff Packet to `feature-design` for structural forks.
  - `harden` / `stabilize-and-improve` (opt-in): execute `audit` -> `stabilize` to gate -> `improve`.
- **Risk-sized staffing:** The coordinator leads by default. A narrow, well-covered feature can run with zero subagents, dispatching only a fresh verifier if defect candidates arise. Honor explicit staffing requests and capacity limits.

Load reference files only when needed:
- Setup and staffing: [harness-profiles.md](references/harness-profiles.md)
- Delegation and artifact templates: [worker-packets.md](references/worker-packets.md)
- Dual category benchmarks: [category-research.md](references/category-research.md)
- Cartography, 8-lens probes, and feature-type profiles: [probe-catalog.md](references/probe-catalog.md)
- Evidence ladder, verification, and atomic tracking: [evidence-and-beads.md](references/evidence-and-beads.md)
- Stabilization gate, regression promotion, and 4-pillar improvement engine: [stabilize-and-improve.md](references/stabilize-and-improve.md)
- Install or update this skill only: [installation.md](references/installation.md)

## 1. Establish the run and pin an immutable baseline

1. **Scope and modes:** Identify the feature, participating repositories/submodules, feature type, active modes, tracker workspace, host/device placement, and whether read-only live/telemetry access is authorized. Infer routine choices; clarify only consequential missing scope.
2. **Pin an immutable baseline:** Preserve uncommitted local work untouched. When the shared checkout is dirty or behind `origin/<default>`, audit against a clean detached worktree or `git archive` snapshot of `origin/<default>` (plus paired submodule SHAs), unless explicitly asked to audit uncommitted WIP (record exact patch/snapshot identity). Never claim a stale local `HEAD` describes `main`.
3. **Feature archaeology:** Before deep probing, inspect `origin/<default>` deltas, open PRs, recent regressions, and relevant open/closed issues so the run does not file already-fixed or already-tracked bugs.
4. **Initialize run state:** Create a compact run directory in the project's temporary/artifact convention or writable scratch containing `run.md`, `coverage.md`, `candidates/`, `verdicts/`, `evidence/`, and `beads.md` (or `tracker.md`). The coordinator owns run state and tracker writes; workers write only to their assigned files and return at most 10 lines.

## 2. Map the feature and build a dual benchmark

1. **Feature Cartography:** Trace the full feature end to end using [probe-catalog.md](references/probe-catalog.md):
   - All entry points (UI, deep links, shortcuts/intents, APIs, webhooks, cron/background jobs, legacy and v2 routes).
   - State transitions, invariants, and where final outcomes are consumed or persisted.
   - Cross-boundary seams (DTO/wire serialization, timeout/deadline/retry alignment, cache writer/reader/invalidator, auth rules).
   - Config, feature-flag, and actor matrix (defaults off vs treatment, guest vs signed-in, single vs multi-tenant, empty vs populated state).
   - **Double-Mock Chasm Map:** explicitly mark every boundary where producer tests mock the consumer and consumer tests mock the producer.
   - **Read-only live/deployed drift:** when authorized and strictly read-only, check deployed revisions, live schema/records, and guardrail/error telemetry against source.
2. **Dual Category Benchmark:** Establish a short benchmark using [category-research.md](references/category-research.md) covering both UX/usability standards and engineering/platform/security/regulatory failure modes for this feature category. Turn decisive criteria into explicit checks before dispatching probes.
3. **Coverage Ledger:** Record concise rows in `coverage.md`: ID, transition/seam, invariant & basis, benchmark criterion, risk, owner, target evidence level (`L1`–`L4`), and status (`exercised`, `source-traced`, or `unverified`). Split partial rows. Name the highest-impact plausible failure and assign an owner even when existing tests are green.

## 3. Probe in risk-sized waves and exercise the feature

1. **Select lenses:** Pick the applicable attack lenses from the 8-Lens Probe Catalog in [probe-catalog.md](references/probe-catalog.md) (Correctness/State, Contracts/Seams, Reliability/Recovery, Data/Caching/Migration, Security/Privacy/Governance, Performance/Resources, Observability/Truthful Metrics, UX/A11y/Friction).
2. **Control then challenge:** Exercise the ordinary control first, then vary inputs, timing, ordering, actors, or failure points implicated by the trace. Prefer deterministic fixtures, controlled clocks, and scripted sequences over random retries.
3. **Demand real seams:** Target **L4 (live target runtime)** where permitted and available, or **L3 (paired cross-boundary contract/replay fixture)** when full runtime is unavailable or slow — never settle for L2 double-mocked unit tests. Check persisted state or downstream effects directly; a success toast or HTTP 200 alone proves nothing.
4. **Exercise the experience (UI or headless):**
   - *UI/interactive:* exercise entry, completion, loading/empty/error/recovery states, back/cancel, repeated actions, permissions/lifecycle interruptions, representative viewports, text scaling, and accessibility on the authorized host/device queue. Measure critical-path speed; do not equate clean screenshots with usability.
   - *Headless (API, worker, CLI, SDK):* exercise public entry points, malformed/boundary inputs, caller error contracts, retries/idempotency, cancellation, and downstream state.
5. **Safety & data handling:** One operator per mutable session; use safe fixtures; redact PII/secrets before sharing logs or screenshots; strictly read-only on production/live systems; real purchases, sends, or external mutations require explicit task authority.
6. **Pre-verification Dedup & Last-Gap Check:** Before closing discovery, merge duplicate symptoms, prune candidates already fixed on `origin/<default>`, and revisit the highest-impact invariant: *"What failure could still pass every check already run?"* Exercise it if feasible or record the exact gap.

## 4. Independently verify and synthesize atomic root causes

1. **Independent verification:** Send every unique defect candidate (batched by shared files/evidence) to a fresh verifier who did not discover it. Skip verifier dispatch when there are zero defect candidates.
2. **Disproof protocol:** Verifiers trace code, inspect safeguards, check reachability through supported entry points, separate product bugs from fixture setup errors, and run focused checks when static reading cannot establish causality.
3. **Disposition & metadata:** Assign `confirmed`, `rejected`, or `unresolved` (never a confidence score or vote), achieved **Evidence Level (`L0`–`L4`)**, and required **Closure Acceptance Boundary** (`source`, `ci`, `simulator`, `device`, `release`, or `production`). Retain rejected candidates. Materially revised claims require fresh verification.
4. **Atomic root-cause synthesis:** Consolidate confirmed findings into **atomic root causes** — one issue per cohesive root cause or indivisible contract fix (never bundle unrelated defects into grab-bag mega-issues). Separate Confirmed Defects, Observability Blind Spots, Tactical Improvements, Structural Redesigns (`feature-design`), and Unresolved Risks.

## 5. Track and stabilize first

Order all remediation into **Stabilize First** (Wave 0: P0/P1 safety, security/privacy, data loss, core breakages, critical blind spots; Wave 1: contract/timing mismatches, state/concurrency races, error recovery, accessibility blockers) before **Improve Second** (Wave 2+).

- **Tracking (`track` / `file-beads`):** Follow [evidence-and-beads.md](references/evidence-and-beads.md). Re-verify against `origin/<default>` and existing issues, file one atomic issue per confirmed root cause with `phase:stabilize|improve` and `acceptance-boundary:<boundary>` labels plus `group:<cohort>` / `lane:<repo-lane>` / `blocks` edges, and read back verified IDs. Keep improvements in the report unless tracking enhancements is requested.
- **Stabilizing (`stabilize` / `harden` / `fix` / `improve-logging`):** Follow [stabilize-and-improve.md](references/stabilize-and-improve.md):
  1. Fix Wave 0 then Wave 1 root causes using the confirmed finding and acceptance check as the contract.
  2. Close critical observability blind spots (stages, durations, failure categories, retries, correlation IDs) without hot-path noise, PII, secrets, or raw OCR/images.
  3. **Promote audit fixtures into permanent regression guards** in the repo test suite so the caught bug class cannot silently return.
  4. Follow the repository's normal independent review, deterministic checks, and delivery workflow. Mark affected evidence stale and rerun targeted checks.
  5. **Unmasking Re-Walk:** After blocking fixes land, re-exercise newly reachable downstream states before declaring the feature ready for improvements.

## 6. Improve second

Once the feature clears (or is scoped past) the Stabilization Exit Gate in [stabilize-and-improve.md](references/stabilize-and-improve.md), evaluate the stabilized path across the **4 Improvement Pillars**:
1. **Friction & Effort Reduction:** Walk the successful path in order; inspect every decision, input, and handoff to see whether the system already knows the answer or asks twice, while preserving purposeful friction (consent, reversibility, accessibility, costly-mistake prevention).
2. **Resilience & Self-Healing:** Replace dead-end errors with stateful in-place recovery, retry preservation, and graceful degradation.
3. **Measured Performance & Responsiveness:** Cut critical-path latency, redundant calls, and memory/payload bloat backed by measured timings or profiles (label unmeasured speed ideas as hypotheses).
4. **Architectural & Test Simplification:** Retire dead v1 paths, collapse duplicate guards, and eliminate double-mock seams.

Route each worthwhile opportunity:
- **Tactical / reversible change:** Specify current behavior, smallest concrete change, and a before/after check. When `improve` or `harden` is active, implement it, run the same task and conditions before vs after, and distinguish measured vs predicted benefits.
- **Structural flow or visual fork:** Emit a **Design Handoff Packet** targeting `feature-design` (or an annotated structural recommendation if `feature-design` is unavailable).

## 7. Finish honestly

Confirm every mapped area has a status, every candidate has a disposition and evidence level, and every confirmed defect has a tracker ID, filing blocker, or report-only disposition. Never claim a feature is bug-free. Present results in this order:

1. **Verdict & Baseline Health:** Stabilize vs Improve readiness, assessed commit/snapshot, and live/read-only caveats.
2. **Stabilize First (Wave 0 & Wave 1):** Confirmed defects by severity/wave, evidence level (`L1`–`L4`), closure boundary, tracker IDs (or filing blocker), and critical observability blind spots.
3. **Improve Second (Wave 2+):** Ranked tactical improvements (concrete change + before/after check) and `feature-design` Handoff Packets.
4. **Dual Benchmark Scorecard:** Category pitfalls, positive criteria, public sources, and feature performance.
5. **Changes Applied & Verification** *(when `stabilize` / `improve` / `harden` ran)*: Changed files/commits, permanent regression tests promoted, unmasking re-walk outcome, and measured before/after delta.
6. **Gaps, Staffing & Artifacts:** Unresolved risks, runtime-blocked checks, actual agent/model/effort invocations and substitutions, and durable artifact paths (never cite expiring scratch screenshots as the sole evidence for a long-lived issue).
