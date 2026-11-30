---
name: feature-design
description: Dig through any existing or planned feature to polish or overhaul its user experience for high function and intuitiveness. Built to run after feature-audit stabilizes upstream behavior (or standalone for greenfield design). Maps UX surfaces and states, roots out usability and craft defects, stabilizes design foundations first, benchmarks real precedents, explores directions or prototypes, and verifies design readiness.
---

# Feature Design

Point this skill at any existing feature (after `feature-audit` stabilizes upstream behavior, or standalone) or at a new feature before implementation. Make the experience intuitive, functional, and cohesive so someone immediately sees where to start, what matters, what each action commits, and how to recover.

- **Existing features:** Work in five stages — **Frame & Excavate -> Diagnose & Benchmark -> Stabilize Design Foundations -> Polish or Overhaul -> Verify Readiness**.
- **Greenfield fast path:** When no implementation exists yet, skip existing-surface excavation and UX stabilization, and run **Frame & Benchmark -> Choose Direction & Prototype -> Verify Readiness**.
- **Seam with `feature-audit`:** `feature-audit` owns upstream functional, contract, data, and reliability stabilization. Consume its Design Handoff Packet, verified findings, and captures whenever present rather than re-auditing them. If UX digging exposes an unfixed functional, data, or reliability defect, never paper over it with UI polish — record it as an **Upstream Stability Blocker** (route back to `feature-audit` or a prerequisite fix) and isolate blocked UX decisions.

## Defaults, modes, and references

- **Modes:**
  - `design` *(default, read-only on production code)*: UX surface excavation (existing features), 6-lens intuitiveness & craft diagnosis, UX Stabilization list, Polish vs. Overhaul direction/prototype, before/after checks, and per-decision readiness verdicts.
  - `critique` *(narrow review)*: annotate a supplied screen, flow, or prototype and show the smallest concrete correction and retest.
  - `track` *(opt-in)*: file UX stabilization items and `Ready for implementation` slices into the project's existing tracker (linking `blocks` edges to any upstream stability prerequisites), without initializing a replacement tracker.
  - `implement` *(opt-in, explicit request only)*: advance **only** scope marked `Ready for implementation` after blocking upstream or UX stabilization prerequisites clear, following the project's normal independent review, deterministic checks, and delivery workflow.
- **Risk-sized staffing:** The coordinator owns UX direction, the Polish-vs-Overhaul call, tradeoffs, and readiness verdicts. Handle narrow, reversible choices directly with zero subagents. Skip any worker assignment that cannot produce new evidence.

Load references only when needed:
- UX excavation, 6-lens audit, classification, and treatment rubric: [ux-excavation.md](references/ux-excavation.md)
- External design research, heuristics, and precedents: [design-research.md](references/design-research.md)
- Staffing, run templates, worker packets, and verification routing: [work-assignments.md](references/work-assignments.md)
- Install, diff, or update this skill only: [installation.md](references/installation.md)

## 1. Frame, ingest, and excavate the feature

1. **Frame and baseline:** Identify the person, their situation, the job to finish, and the observable completion outcome. Pin scope, target platforms, active modes, and the assessed commit/build/dirty state (preserve uncommitted work; never claim a stale local `HEAD` describes `main`). Read relevant design-system, token, and platform HIG guidance.
2. **Ingest upstream evidence:** Consume any `feature-audit` Design Handoff Packet (`User & Goal`, `Verified Audit Evidence`, `Hardest Moment`, `Product Constraints`, `Structural Fork`, `Observable Acceptance Bar`), verified captures, support themes, or prior research.
3. **Excavate the UX surface *(existing features)*:** Follow [ux-excavation.md](references/ux-excavation.md) to map all entry points, every screen/sheet/modal/inline control/copy/transition, the 10-state matrix (`first-run`, `empty`, `loading`, `populated`, `dense/extreme`, `editing/dirty`, `validation/error`, `offline/degraded`, `permission/restricted`, `success`), design-system adherence vs. drift, and implemented capabilities vs. stated assumptions.
4. **Set a testable quality bar:** Name the moment most likely to cost time, confidence, or control, and write an observable bar before drawing (e.g., *"Reviewing a recurring edit shows which dates change before saving and returns without losing edits"* — never *"make it intuitive"*). Label direction-changing assumptions.
5. **Run workspace:** For broad multi-screen features, create a compact run directory (`run.md`, `ux-audit.md`, `direction.md`, `verification.md`, `evidence/`). Skip run directories for narrow single-screen or copy decisions. Workers write only to assigned files and return at most 10 lines.

## 2. Diagnose issues and benchmark precedents

1. **Exercise the current experience *(existing features)*:** Where permitted and available, inspect the live rendered flow (browser or queued simulator/device; one operator per mutable session) across representative viewports, text sizes, themes, and input modes. Walk the task action-by-action with realistic and dense content. If runtime is unavailable, trace source/frames and mark rendered or interactive checks as gaps.
2. **Apply the 6-Lens Design & Intuitiveness Audit:** Using [ux-excavation.md](references/ux-excavation.md), root out issues across Mental Model & Intuitiveness, Task Flow & Functional Friction (preserving purposeful friction: consent, reversibility, accessibility, costly-mistake guards), Information Architecture & Visual Hierarchy, Design System Coherence & Craft, State Completeness/Feedback/Forgiveness, and Operability & Universal Access.
3. **Isolate upstream blockers:** Separate **Upstream Stability Blockers** (missing data, broken state transitions, unreliable saves, missing error signals) from UX issues and route them back to `feature-audit` or a prerequisite engineering fix.
4. **Benchmark external precedents:** Follow [design-research.md](references/design-research.md) to compare the hardest decision against real, inspectable external examples or published standards. Link the exact screen, flow, or source; record what differs here; turn one lesson into an observable check before drawing; keep private identifiers out of searches; and mark missing benchmark evidence as a gap/hypothesis.

## 3. Stabilize design foundations, then choose polish vs. overhaul

1. **UX Stabilization First:** List concrete design-foundation fixes needed for coherence and operability before layering new polish or flows: broken layouts/overflows, accessibility blockers, dead-end states, ambiguous commitments, missing feedback, and design-system drift.
2. **Throwaway-Work Guard:** Cross-check UX stabilization items against any planned overhaul. Fix shared tokens, primitives, invariants, and kept screens first; fold visual tweaks on screens slated for replacement directly into the overhaul so throwaway UI is not polished twice.
3. **Make the treatment call:** Choose and justify one direction using the rubric in [ux-excavation.md](references/ux-excavation.md):
   - **Keep as-is** when evidence shows the flow works cleanly and apparent friction is protective.
   - **Targeted Design Polish** when the mental model and structure are sound, and clarity, hierarchy, defaults, microcopy, missing states, or craft need elevation.
   - **Structural UX Overhaul** when the mental model, information architecture, navigation, or interaction paradigm fights the user's goal.
4. **Enforce the capability boundary:** Design the strongest experience supported by current stabilized behavior first. Keep enhancements requiring new backend, data, or platform capabilities separate as labeled **Capability Proposals** with explicit dependencies.

## 4. Design, prototype, and shape for high function and intuitiveness

1. **Explore forks, refine settled paths:** When a real structural or interaction fork exists, sketch meaningfully different alternatives, compare them at the hardest moment and recovery cost, choose one, and name the tradeoff given up. When product conventions already settle the path, invest directly in crisp execution.
2. **Build the smallest decisive artifact:** Match medium to the question — real-copy wireframes for placement, target-size rendered screens for visual hierarchy, interactive scratch prototypes for timing/focus/recovery, or annotated captures for `critique`. Keep scratch prototypes strictly separate from production code.
3. **Shape every artifact against the 6-Craft Lenses:**

| Craft lens | What the design must make obvious and effortless |
| --- | --- |
| **Immediate comprehension** | Compose realistic and dense content. Make reading order clear via alignment, scale, weight, contrast, grouping, and whitespace. Controls signal affordance without tutorials; key comparison values stand out. |
| **Directness & minimal effort** | Pre-fill what the system already knows; favor recognition over recall; place controls in context; preserve user input across back/retry; stage secondary 20% complexity via progressive disclosure. |
| **Product character & coherence** | Reuse product tokens, type roles, spacing rhythm, and standard components cleanly. Strip competing accents, redundant labels, and ornamental filler copy. |
| **Action, commitment & forgiveness** | Show exact labels, sensible defaults, the point of commitment, cost/audience disclosure before acting, immediate feedback, and recognizable completion. Provide back, cancel, edit, or undo matching risk. |
| **Branch & edge resilience** | Design empty, loading, error, offline, interruption, partial result, and lost-permission states explicitly — show what survives, what the user sees, and their next recoverable action. |
| **Universal operability** | Hold hierarchy across narrow layouts, long strings, and large text/Dynamic Type. Specify focus order, accessible names, announcements, keyboard/alternate input, non-color cues, and reduced motion. |

## 5. Verify design readiness and finish honestly

1. **Before vs. After walkthrough:** Walk the current and proposed designs (or greenfield flow) from entry to completion on realistic data, the hardest variation, and the precedent check. Record starting state, action, observed result, and concrete delta. Mark behavior that was only specified (not exercised in a prototype/runtime) as runtime-untested. If the design misses the bar, revise the artifact and rerun affected checks.
2. **Track consequential transitions:** For multi-step or high-risk flows, record expected user-visible outcome, ordinary and breaking cases, inspected frame/interaction, and result against one identifiable design revision.
3. **Fresh independent check:** Require an independent verifier (who neither authored the design nor originated the claim, batched on the same artifact revision with raw artifacts and constraints) whenever a mistaken choice could expose private data, commit money, or cause hard-to-reverse harm, for core navigation/workflow overhauls, or when credible evidence conflicts. Any revision invalidates prior checks on affected decisions.
4. **Issue scoped verdicts per design decision** (never emit numeric usability scores, organizational sign-offs, or claims of measured user comprehension without user testing):
   - **Ready for implementation:** Core task, critical variation, and benchmark check pass at required fidelity, including operability for the intended audience. Cite artifact evidence and carry untested runtime checks forward as acceptance scenarios.
   - **Revise:** Artifact exposes a consequential problem. Name who gets stuck, where, and the required change.
   - **Evidence needed:** Benchmark evidence or required interaction/runtime material is missing or inconclusive. Holds **only** the affected decision; name the smallest missing observation.
5. **Present the result in this order:**
   1. **Headline & Treatment Call** (`Targeted Polish` / `Structural Overhaul` / `Keep` / `Greenfield`) + #1 highest-impact change and why.
   2. **UX Diagnosis & Upstream Gate:** `UX Stabilization` items, `Polish / Overhaul` opportunities, and any `Upstream Stability Blockers` routed to `feature-audit`.
   3. **Chosen Design, Tradeoffs & Capability Proposals:** Artifact pointers, decisive fork rationale, and capability-dependent proposals kept separate.
   4. **Before/After Checks, Independent Verification & Readiness Verdicts:** Directly observed deltas vs. predicted benefits, verifier outcomes, and per-decision verdicts.
   5. **Reusable Acceptance Scenarios & Ledger:** Observable scenarios for implementers and follow-up `feature-audit`, plus coverage status, actual worker routes/substitutions, and artifact paths.
