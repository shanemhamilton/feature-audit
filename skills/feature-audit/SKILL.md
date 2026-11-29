---
name: feature-audit
description: Find concrete UI improvements, reduce unnecessary user effort, and uncover defects in an existing feature end to end. Research common category pitfalls and effective designs to guide checks, size investigation to risk, independently verify findings, and file confirmed defects in Beads. Use for feature-wide audits.
---

# Feature Audit

Given a feature name, identify a representative user and task from the product.
Return a prioritized set of changes that would improve that task. Look for friction
even when the feature works correctly. Verify defect claims independently.

## Defaults and scope

- The coordinator leads by default. Size each wave from distinct questions, risk and
  available capacity. For a narrow feature, inspect and run checks directly, then
  send any candidates to one fresh verifier. A clean, well-covered run can use zero
  subagents. Honor explicit staffing requests and report any capacity limits.
- File independently confirmed defects in Beads by default. A report-only request
  disables tracker writes. Logging changes and other fixes each require a request.
- Use the configured subscription routes and the project's device placement rules.
  Prefer local interaction where permitted. Release requirements apply separately.

Read [harness-profiles.md](references/harness-profiles.md) during setup,
[worker-packets.md](references/worker-packets.md) before delegation, and
[evidence-and-beads.md](references/evidence-and-beads.md) before verification and filing.
Read [installation.md](references/installation.md) only for installation or updates.

## 1. Establish the run

1. Identify the feature, repository, instructions, and modes: `audit`, `file-beads`
   (default on), `improve-logging` (default off), or `fix` (default off). Infer routine
   choices; clarify only consequential missing scope.
2. Record the commit and dirty state. Preserve uncommitted work; identify an immutable
   snapshot when modified files are in scope. Do not claim HEAD describes dirty files.
   Keep the assessed baseline stable.
3. Resolve the tools, routes, device placement, and tracker workspace needed for this
   run. Inspect additional capabilities when a planned assignment requires them.
4. Create a small run directory in the project's existing temporary/artifact convention
   or writable scratch. Use `run.md`, `coverage.md`, `candidates/`, `verdicts/`,
   `evidence/`, and `beads.md`. Plan durable storage before linking evidence from beads.
5. Name the actor, user goal, and observable completion condition. Pin each
   participating repo or build as needed. Start with existing tests, design decisions,
   and relevant past issues. Record which behaviors their evidence actually covers.

Keep `run.md` concise: source, scope, modes, model routes, assignment counts, concurrency,
execution host/device, phase, blockers, and artifact paths. The coordinator owns run
state and Beads writes; workers own separate report files. Do not copy long worker
reports into the coordinator's context.

## 2. Map and allocate

Establish a short [feature-category benchmark](references/category-research.md) for
every audit. Research common pitfalls and what good looks like using public sources,
or reuse applicable sourced research. Turn the most relevant criteria into checks
before allocating work. The coordinator usually handles this directly.

Have the lead trace the full user journey and its dependencies: screens, state transitions,
services, backend functions, data, lifecycle, and recovery. Establish design intent from
existing designs, documentation, and consistent app patterns. Label inferred intent.

For each important transition in `coverage.md`, record the expected outcome and its
basis, risk, owner, check, evidence, and status (exercised, source-traced, or unverified).
Split a row when only part of its behavior was checked. For writes, check the resulting
state where the user or downstream consumer relies on it. A success banner alone cannot
establish that a saved change survives reload. Select relevant checks across these areas:

- Correctness: wrong results, races, stale state, cancellation, duplicates, boundary inputs.
- Reliability: errors, retries, permissions, offline behavior, lifecycle, partial failures.
- Performance: critical-path timing, redundant work, resource growth, responsiveness.
- UX/UI: clarity, navigation, feedback, visual consistency, accessibility, design intent.
- Observability: stage visibility, error context, correlation, timing, data exposure.

For consequential transitions, write the rule that must hold across the handoff,
where to observe it, and how the implementation could violate it. Trace normal entry,
state changes and the final consumer. Inspect the actual assertions in existing tests.
A test that stops at a mocked handoff leaves the downstream outcome unverified.

Choose stress cases from the traced behavior. For a persistent write, interrupt it
between commit and acknowledgement, retry, then read back the records. For an async
view, complete an older request after a newer one and inspect the resulting state.
For stored data, include an older supported record when the reader has changed.
Use the cases that threaten this feature's rules. Record the highest-impact plausible
failure and give its check an owner, even when existing tests are green.

## 3. Investigate in waves

Send self-contained worker packets. Workers inspect and report; they do not modify
product code, file beads, or overwrite shared artifacts.

Exercise the ordinary case as a control, then vary the input, timing, actor, or
failure point implicated by the trace. Prefer a small deterministic fixture, an
existing clock, or a scripted sequence over repeated random attempts. Observe the
user result and any relevant persisted state or downstream effect. When execution
is blocked, trace the full path and record the missing observation.

Require a concrete trigger, expected/actual behavior, user impact, source references,
evidence, and a discriminating check for each candidate. Separate hypotheses and design
suggestions from demonstrated defects. Require no minimum finding count. Measure speed
claims or label them as hypotheses.

Bundle related lenses that need the same files or fixture. Split work when independent
questions can proceed in parallel or need different capabilities. Reuse an investigator
for adjacent follow-up on the same baseline. Pass short packets with evidence pointers.
Before stopping, revisit the highest-impact rule. Identify the failure that could
still pass the checks already run. Exercise that case if feasible or mark the gap
with its consequence and next check. The lead can do this directly.
Open another wave only for a named coverage gap or unresolved question with a feasible
check that could change the result. Otherwise stop discovery, preserve duplicate IDs
and their shared cause, and record what remains unverified.

## 4. Exercise the feature

Use the browser, device, or project-required queue appropriate to the feature. For a
headless feature, exercise its public entry point and downstream outcome. Record the
host, build/source, fixture, and relevant device or viewport settings.

Exercise entry, completion, loading/empty/error states, recovery, back navigation,
repeated actions, and relevant permissions/lifecycle transitions. Use representative
sizes, text scaling, and accessibility checks where applicable. Keep screenshots and
interaction steps/recordings tied to the assessed source. Measure speed; do not equate
attractive screenshots with usability.

Walk the successful path once from the user's perspective. In the existing coverage
notes, reconstruct its required actions in order. For each decision, input, or
handoff, identify what new information or protection it contributes. Check whether
the system already knows the answer and whether the user could reach the same
outcome more directly. Use this baseline when ranking changes. Give more weight
to effort reproduced on the task than to a speculative addition. For headless features use the caller's equivalent task. Reuse the same trace
and benchmark for this pass. Check whether the apparent friction serves a real
purpose such as consent, reversibility, accessibility, or preventing a costly mistake.

For each worthwhile opportunity, show the current experience and the smallest specific
change: proposed wording, an interaction change, a better default, or fewer steps.
Connect it to the user's goal and attach a before/after check (for example, can a
keyboard user recover without re-entering a valid field?). Mark the benefit as
predicted until tested. If only source is available, name the observation still needed.
If the evidence supports keeping the flow as it is, explain why.

Give each mutable session one operator at a time. Use safe fixtures and redact
sensitive data before sharing screenshots, logs, or recordings with workers or Beads.
When the required runtime is unavailable, continue source review and identify the
missing scenario and the smallest check that would resolve it. Real purchases, sends,
and other external effects require task authority.

## 5. Verify independently and adjudicate

Give each unique defect candidate to a verifier who did not discover it. Batch candidates
with shared dependencies or evidence into one fresh assignment where practical. Skip
verification dispatch when there are no defect candidates.

Require verifiers to trace the code, inspect safeguards, and attempt to disprove the
claim. Use focused runtime reproduction/checks when needed. Static confirmation is
sufficient only when the complete source path establishes the trigger and effect;
state its limits. Check reachability through a supported entry point and distinguish
a product failure from fixture setup. An inconclusive or passing attempt at an
intermittent failure leaves the claim open unless the evidence rules out its trigger.
Record actual commands and outcomes.

Use `confirmed`, `rejected`, or `unresolved`, with reasons and evidence. Verification is
not a vote or confidence score. Escalate disputed causality, severity, or design intent
to the lead. A materially revised claim needs fresh independent verification.

## 6. File confirmed issues

When filing is enabled, the coordinator follows the Beads contract and grouping rules
in [evidence-and-beads.md](references/evidence-and-beads.md). Create or update one
issue per confirmed root cause and read back the resulting IDs and relationships.

Ground UX defects in observed behavior and established intent. Include supported improvement
opportunities in the report by default. File enhancements only when requested. Retain unresolved
candidates in the report without presenting them as confirmed bug beads.
If filing is enabled and Beads is unavailable, prepare complete issue records, mark filing blocked, and report
the limitation. Do not initialize a replacement tracker or claim prepared records are filed.

## 7. Apply requested changes only

For `improve-logging`, have the lead select diagnostics for stages, durations, failure
categories, retries, cancellation, and correlation. Reuse logging conventions; avoid
hot-path noise, credentials, images, raw OCR, and sensitive user data. Delegate bounded
changes after capturing the audit baseline.

When the user asks to improve the feature, implement the selected, in-scope change
and compare the original and revised paths using the same task and conditions. Report
what changed and which user benefits still require validation. For a bug fix use the
confirmed finding and acceptance check as the implementation contract.
Follow the repository's normal independent review, deterministic checks, and authorized
delivery workflow. Audit verifier counts do not add an implementation review panel.
Record assessed and changed/reviewed sources separately. Mark affected evidence stale
after relevant changes and rerun the targeted checks.

## Finish honestly

Check every mapped area/interaction has a status, every candidate has a disposition,
and every confirmed issue has a bead ID, filing blocker, or report-only disposition. Report actual assignments,
substitutions, and unreviewed/runtime-blocked areas. Never claim the feature is bug-free.

Lead with the first change worth making and why. Weigh user impact, strength of
evidence, and implementation effort where known. Label each item as a verified
defect or an improvement opportunity. Include the concrete change and how to tell
whether it helped. If neither is supported, report the outcome and most important gap. Return scope/source, confirmed issues by severity with bead IDs when filed, runtime evidence,
requested changes/checks, unresolved risks, and artifact paths. Include the main category pitfalls,
positive criteria, sources, and how the feature performed against them. Retain necessary evidence
in the project's durable store; temporary screenshots alone are insufficient as the only
evidence referenced by a long-lived bead.
