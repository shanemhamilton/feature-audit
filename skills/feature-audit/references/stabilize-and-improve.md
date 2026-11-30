# Stabilize First, Improve Second

Use this guide when executing **Section 5 (Stabilize)** and **Section 6 (Improve)**, or when structuring remediation roadmaps during an audit.

## 1. Stabilization Waves and Exit Gate

Group stabilization work into two ordered waves before investing in tactical improvements:

- **Wave 0 — Stop the Bleeding & Blind Spots:** P0/P1 safety, security/privacy/consent violations, data corruption or loss, core journey breakages, and missing stage/error observability that hides whether fixes work.
- **Wave 1 — Contracts, State & Recovery:** Client-server schema/deadline mismatches, concurrency/cancellation/retry races, cache invalidation bugs, broken error recovery routes, and P1 accessibility blockers.

### Stabilization Exit Gate

Declare the feature **stabilized** only when all four criteria hold for the in-scope paths:
1. All confirmed Wave 0 and Wave 1 root causes are fixed (or explicitly blocked/gated with user-safe fail-closed behavior and tracked blocker).
2. Every fixed root cause has a **promoted permanent regression test** in the repository's suite (preferring `L3` cross-boundary contract/replay tests over new mocks).
3. Critical lifecycle stages and failures emit structured, correlation-friendly diagnostics without PII, secrets, credentials, or hot-path spam.
4. An **Unmasking Re-Walk** has exercised downstream transitions that were previously unreachable behind the broken path.

## 2. Promoting Audit Fixtures into Permanent Regression Guards

Temporary audit scripts in `tmp/` prove a bug once; permanent tests prevent it from returning.
- Convert `L3` seam probes (e.g., lost-acknowledgement retries, exported producer payloads validated by consumer schemas, older-record decoders, boundary metric cohorts) into standard repository tests before closing a stabilization task.
- Keep the failing-before / passing-after assertion explicit so future refactors cannot silently reintroduce mocks across that seam.
- Do not delete safety guards or relax assertions to make metrics or builds pass.

## 3. Unmasking Re-Walk Protocol

Fixing an early failure (such as a camera startup crash, missing upload field, or dropped wire receipt) often exposes latent defects in downstream stages that never ran before.
- After Wave 0/1 fixes pass their unit/contract checks, re-walk the downstream flow end to end against the updated code.
- If a newly exposed failure is found, classify it (new Wave 1 stability defect vs Wave 2 improvement) and verify/track it rather than silently expanding scope past what was tested.

## 4. The 4-Pillar Improvement Engine (Wave 2+)

Once the baseline is reliable, evaluate improvements across four concrete pillars:

1. **Friction & Effort Reduction:** Reconstruct every decision, input, and handoff along the primary journey. Ask: *Does the system already know this? Can two steps become one? Are defaults sensible? Is context preserved on error or back navigation?* Always verify whether apparent friction serves a real safeguard (consent, reversibility, accessibility, or preventing a costly mistake) before removing it.
2. **Resilience & Self-Healing:** Turn dead-end error states into actionable recovery on the same surface (preserve entered fields, offer alternative fallback paths such as photo import or manual entry, add idempotent retries).
3. **Measured Performance & Responsiveness:** Trim duplicate network/storage round-trips, oversized media uploads, or blocking UI work. Back every speed claim with before/after measurements or profiles; label unmeasured ideas as hypotheses.
4. **Architectural & Test Simplification:** Remove confirmed dead legacy code paths, consolidate duplicated guards/validators, and replace brittle double-mocked tests with thin shared contract checks.

### Before / After Delta Proof

For every implemented tactical improvement:
- Run the exact same representative task, fixture, and conditions before and after the change.
- Record concrete deltas (steps removed, latency/payload change, preserved field state, accessibility behavior).
- Mark unmeasured user-comprehension or production conversion benefits as **predicted** until validated with users or live telemetry.

## 5. Tactical Improvement vs. `feature-design` Handoff

Keep **tactical, single-direction improvements** inside `feature-audit`: clearer copy, better defaults, preserving context on retry, removing redundant steps, measured latency wins, and code simplification.

Emit a **Design Handoff Packet** to `feature-design` when the improvement requires a structural flow change, competing interaction models, new visual hierarchy, or multi-state prototyping (e.g., redesigning a multi-step recovery flow or navigation structure). If `feature-design` is unavailable, present the packet as a structured design recommendation with explicit assumptions.

```text
### Design Handoff Packet -> feature-design
- User & Goal: <who, context, job to finish, observable completion>
- Verified Audit Evidence: <confirmed defect/friction IDs, source/runtime captures>
- Hardest Moment: <where time, confidence, or control breaks today>
- Product Constraints: <stated capabilities, safety/consent/commerce invariants>
- Structural Fork: <the competing directions or tradeoff to resolve>
- Observable Acceptance Bar: <concrete task check a future audit can verify>
```
