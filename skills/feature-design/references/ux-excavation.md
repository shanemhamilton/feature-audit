# UX Excavation, 6-Lens Audit, and Treatment Rubric

Use this reference during **Stage 1 (Excavate)**, **Stage 2 (Diagnose)**, **Stage 3 (Stabilize & Call Treatment)**, and **Stage 5 (Verify)** when pointing `feature-design` at an existing feature.

## 1. Upstream `feature-audit` Handoff Intake

When `feature-audit` ran upstream, ingest its **Design Handoff Packet** and verified artifacts directly instead of repeating functional discovery:

| Handoff Packet field | How `feature-design` uses it |
| --- | --- |
| `User & Goal` | Seeds Stage 1 person, situation, job, and observable completion condition |
| `Verified Audit Evidence` | Pins baseline commit, confirmed/fixed defects, runtime captures, and friction notes |
| `Hardest Moment` | Focuses Stage 2 benchmarking and Stage 4 alternative exploration |
| `Product Constraints` | Sets non-negotiable capability, safety, consent, commerce, and data invariants |
| `Structural Fork` | Defines the competing mental models or interaction paradigms to evaluate |
| `Observable Acceptance Bar` | Anchors Stage 1 quality bar and Stage 5 Before/After & follow-up `feature-audit` check |

Also inspect the repository's design system, typography/color tokens, component library, platform HIG notes, and any prior support themes or usability notes.

## 2. UX Surface Cartography Checklist (5 surfaces)

Map these five surfaces before diagnosing or sketching:

1. **Entry points & discovery:** Primary navigation, deep links, notifications, empty-state CTAs, shortcuts, and secondary triggers — note what context each carries in.
2. **Screens, sheets & transitions:** Every screen, modal, sheet, inline control, label, helper text, confirmation, and navigation transition from entry to final state.
3. **10-State Matrix:** Inspect `first-run`, `empty`, `loading`, `populated`, `dense/extreme` (long names, large lists, edge values), `editing/dirty`, `validation/error`, `offline/degraded`, `permission/restricted`, and `success/confirmation`. Record missing, dead-end, or contradictory states.
4. **Design-system adherence vs. drift:** Compare typography roles, spacing, component variants, icons, tone, and interaction patterns against the product's design system and sibling surfaces.
5. **Implemented capability vs. stated assumption diff:** Verify what the code and APIs actually support today (reversibility, draft saving, validation timing, latency, permissions) so proposed UX never promises unavailable behavior silently.

## 3. The 6-Lens Design & Intuitiveness Audit

| Lens | What breaks function or intuitiveness | High-signal checks |
| --- | --- | --- |
| **1. Mental Model & Intuitiveness** | Jargon, hidden state, misleading affordances, unexpected side effects, mode confusion | Can a first-time user predict what the primary control does without reading help text? Does system wording match the user's real-world concept? |
| **2. Task Flow & Functional Friction** | Redundant questions, dead-end steps, lost input on back/retry, misplaced confirmations, missing shortcuts for repeat users | Walk every action in order: does the system re-ask known facts? Preserve valid input on error/back? Separate protective friction (consent, irreversibility) from busywork? |
| **3. Information Architecture & Hierarchy** | Weak focal point, competing primary actions, buried key decision values, flat density or premature split across steps | Cover controls and scan at target viewport: does the decision value win attention first? Are related controls grouped and secondary options tucked behind progressive disclosure? |
| **4. Design System Coherence & Craft** | Token drift, bespoke one-off widgets, inconsistent spacing/alignment, noisy badges, robotic or apologetic filler copy | Diff components and tokens against comparable sibling screens; check alignment grids, truncation, and concise plain-language microcopy |
| **5. State Completeness, Feedback & Forgiveness** | Missing loading/empty/error UI, silent commits, vague error prose, unrecoverable destructive or costly actions | Exercise all 10 states; verify immediate response on input, explicit audience/cost disclosure before commitment, clear completion proof, and undo/edit/cancel paths |
| **6. Operability & Universal Access** | Keyboard/focus traps, missing accessible labels/announcements, tiny touch targets, Dynamic Type clipping, color-only cues, jarring motion | Test narrow widths, 200%/large text scaling, keyboard-only navigation, focus restoration after modal dismissal, contrast, and reduced-motion behavior |

## 4. Finding Classification and Throwaway-Work Guard

| Category | Definition | Where it routes |
| --- | --- | --- |
| **Upstream Stability Blocker** | Unfixed functional bug, race, data loss, broken API contract, or missing error signal exposed while digging | Route back to `feature-audit` (or prerequisite engineering fix); mark dependent UX decisions blocked until resolved |
| **UX Stabilization** | Broken layout/overflow, P1 accessibility blocker, dead-end state, missing feedback, ambiguous commitment, or token/component drift | Fix first in Stage 3 before polish/overhaul (subject to Throwaway-Work Guard below) |
| **Polish / Overhaul Opportunity** | Mental-model mismatch, redundant step, weak hierarchy, clumsy copy, or sub-optimal flow on a working foundation | Address via **Targeted Design Polish** or **Structural UX Overhaul** in Stage 4 |
| **Capability Proposal** | Improvement requiring new backend endpoints, undo persistence, new data fields, or platform permissions | Keep separate from current-constraint design with explicit dependency notes |

**Throwaway-Work Guard:** Before scheduling UX stabilization work, compare every UX stabilization item against the chosen Stage 3 direction. Fix shared tokens, reusable primitives, accessibility infrastructure, and kept screens first; fold visual fixes on screens being replaced directly into the Stage 4 overhaul so no throwaway UI is polished twice.

## 5. Treatment Call Rubric

- **Keep as-is:** Core task passes the quality bar cleanly, states are complete and accessible, and remaining friction protects consent, accuracy, or reversibility. Explain why changes would add complexity without gain.
- **Targeted Design Polish:** Users understand the structure and sequence, and the flow reaches the goal without structural detours, but hierarchy, copy, defaults, missing edge states, visual craft, or accessibility details degrade confidence or speed.
- **Structural UX Overhaul:** The mental model fights user expectations, key decisions happen in the wrong order or on the wrong surface, context is repeatedly lost across fragmented steps, or incremental polish cannot meet the quality bar.

## 6. Before / After Verification Rubric

Walk identical realistic scenarios (normal path, dense/long content, and hardest error/recovery branch) on the baseline and proposed designs:
- **Directly observed / structural deltas:** Steps removed, decisions surfaced earlier, preserved field state on error/back, layout survival at narrow width or large text, focus restoration, and eliminated ambiguity at commitment.
- **Predicted benefits (must be labeled `predicted`):** Expected reduction in user hesitation, support tickets, or task completion time until observed with real users or post-ship metrics.
