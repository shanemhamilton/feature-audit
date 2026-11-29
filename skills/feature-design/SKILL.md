---
name: feature-design
description: Design a new product feature or redesign an existing flow before implementation. Use for interaction choices, visual direction, prototypes, and design-readiness reviews of proposed screens. Produces a concrete design tested against the user's task. Use feature-audit for investigating shipped behavior and defects.
---

# Feature design

Make the feature a person would want to use. Show where they enter, what draws their attention, what decision they can make, and how they know it worked. The output is a design someone can inspect and build from. Keep production edits, delivery, and tracker work outside this skill. If the request also asks for implementation, advance only the scope marked Ready for implementation under the project's normal workflow. Revise or gather the missing evidence for unresolved decisions before building that part.

## Start with the decision

- Name the person, their situation, the job they came to do, and what observable outcome would finish it. Identify the moment most likely to cost them time, confidence, or control. Use supplied research, screenshots, support themes, or an audit finding. Label assumptions that could change the direction.
- Inspect the nearest comparable surface in this product. Read the relevant design guidance and capture the conventions worth keeping, such as terminology, navigation, component behavior, typography, or tone. For a redesign, pinpoint what already works and the exact decision the current design makes difficult. For a new feature with little context, proceed with an explicit working assumption.
- Treat stated product behavior as a design constraint. Keep capabilities, audiences, channels, and promises grounded in the brief. First show the smallest design that works with the stated behavior. For example, offering undo promises that the underlying action is reversible. When a new capability would materially improve the experience, label it as a proposal with its dependency and keep it separate from the current design.
- Set a task-specific quality bar before drawing. For example, “A person reviewing a recurring event can tell which dates will change before saving and can go back without losing the edit.” “Make it intuitive” gives the designer nothing to test.

## Size the work to the decision

The coordinator owns the direction and readiness verdict. Handle a narrow, reversible decision directly. A label change can take a sourced comparison and a walkthrough without any subagents. For a broader flow, delegate when working independent questions in parallel would save meaningful time or context, or a question needs a capability the lead lacks. For example, one worker can inspect how comparable products communicate visibility while another checks how the proposed hierarchy holds up at large text sizes. Bundle questions that require the same interaction or evidence. Before dispatch, ask what the worker can observe that would change the decision. If the required artifact is missing and no worker can obtain or exercise it, record the gap directly. For example, a second reading of static frames cannot verify keyboard focus after dismissing a dialog.

Before dispatch, consult the [assignment and verification guide](references/work-assignments.md). Use the least expensive capable route allowed by the active harness and project. Give each worker a distinct question and evidence to return. Keep one operator on a mutable prototype, share the capture, and reuse a worker for adjacent follow-up. Keep independent review separate from design authorship. Open another round only when a specific check could change a decision.

## Find what the best examples do

Use the product's own pattern as a baseline. Before choosing a direction, compare it with a strong external example of the same decision in a real product or published design system. You can reuse an existing comparison if its cited evidence still fits. When the category is novel, look for an analogous decision across categories. Explain why the example earns its place, such as observed user research or an inspectable interaction that solves the same problem. The [research and precedents](references/design-research.md) give starting points and examples of how to make the comparison.

Link the exact screen, flow, or source. Record what it demonstrates, what differs here, and which design choice that informs. Before drawing, turn one lesson into an observable check for this feature. For instance, GOV.UK lets people correct one answer without repeating unrelated steps. In a booking redesign, try changing the pickup time and check that the other trip details survive. A familiar logo or gallery thumbnail is weak evidence for how an interaction works. If comparable evidence is unavailable, identify the gap and treat the borrowed idea as a hypothesis.

## Choose and show a direction

When there is a real fork, sketch meaningfully different ways to complete the task. An in-place edit and a separate review step change control and effort. Two palettes on the same flow answer a visual question only. Compare the alternatives at the hardest moment, including the cost of a mistake. Choose one and name the benefit you give up by choosing it. When the existing convention already settles the choice, use it and spend the time refining execution.

Make the smallest artifact that lets someone judge the choice. Use the requested medium. A compact wireframe with real labels can settle placement. For visual direction, render representative screens and inspect them at target size. For a choice that depends on timing, focus, navigation, or recovery, exercise a prototype where possible. A linked or annotated sequence can communicate an intended transition when interaction is unavailable. For a critique, annotate the supplied design and show the proposed correction. Keep scratch prototypes separate from production code.

Use these questions to shape the artifact.

| Question | What to show |
| --- | --- |
| What deserves attention first? | Compose one representative state with realistic content. Name the intended reading order. Use alignment, scale, weight, contrast, grouping, and whitespace to make that order visible. In a dense tool, preserve the comparisons people need to make. |
| What makes this feel like this product? | Pick a concrete visual or behavioral detail rooted in its character and task. Show how it helps orientation, recognition, or enjoyment. Reuse its type roles, components, and tokens where they fit. Remove competing accents, redundant labels, and ornamental copy. |
| What will my action do? | Show exact labels, meaningful defaults, the point of commitment, immediate feedback, and how the user knows the final outcome. Where a choice has a cost or audience, disclose it at the decision. Give back, cancel, edit, or undo the behavior the situation warrants. |
| What if my situation changes? | Design the branches that alter the task, such as an empty result, interruption, failed save, or lost permission. Show what survives, what the person sees, and their next action. Give attention to the most consequential branch. |
| Can I still do this another way? | Adapt the same hierarchy and actions to the relevant narrow layout, long content, or large text. Specify focus order, accessible names, state announcements, alternate input, non-color cues, or reduced motion where the design relies on them. Use guidance for the target platform. |

## Decide whether the design is ready

Walk the proposed design from entry to a recognizable outcome with realistic data. Try the hardest relevant variation against the bar set at the start. Report the starting state, action, and result for each. Show what the artifact demonstrates and mark behavior that is only specified for later testing. Reading source material or writing a future acceptance test does not exercise a design. When the design misses the bar, revise the artifact and rerun the affected check. Carry out revisions within the requested scope. In review-only work, show the smallest correction and the retest.

For a flow with several consequential transitions, keep a short record against one identifiable version of the design. For each transition record the expected user-visible outcome, the ordinary case and the variation that might break it, the frame or interaction inspected, and the actual result or gap. An annotated frame or a few lines in the response suffice. Ask what mistake could still pass the happy path. For example, review a recurring edit first with one occurrence selected, then with the whole series selected. Check whether the scope stays visible at the point of commitment.

Before marking a decision ready, get a fresh independent check if a mistaken design choice could expose private information, commit money, or cause similarly hard-to-reverse harm, or if credible conflicting evidence could change the direction. Batch related decisions on the same artifact revision with one verifier who neither authored the design nor originated the claim. Give them the task, constraints, and raw artifact so they can try to disprove the claim. Reconcile their observation with the evidence. A demonstrated problem means **Revise**. If a needed verifier, observation, or tool is unavailable, or the evidence remains inconclusive, mark only the affected decision **Evidence needed**. After changing the design, rerun affected checks and renew any required independent check on that revision.

Use one of these conclusions for the **specific design decision**.

- **Ready for implementation** when the core task, critical variation, and check drawn from the sourced benchmark pass at the fidelity the decision requires, including an operable design for the intended audience. Point to the evidence in the artifact. Name the decision that is ready, such as toolbar placement. Carry untested runtime behavior and questions for users forward with a clear acceptance scenario.
- **Revise** when the artifact reveals a consequential problem. Identify who gets stuck, where, and what must change. Visual polish cannot compensate for an ambiguous commitment or inaccessible primary action.
- **Evidence needed** when a relevant sourced benchmark is missing or the available material cannot establish essential behavior, visual treatment, or product constraints. Name the smallest missing observation. A still can establish visual priority. Keyboard operation needs an interaction check, and a claim about what people understand needs evidence from people.

For an early exploration, state what the concept settles and what needs a prototype. Keep a narrow decision brief. Present the chosen design or annotated artifact first, followed by the decisive tradeoff, the checks actually run and their outcomes, and the remaining validation. When work was delegated, identify who checked what, the route actually used, and any substitution that affected coverage. End with an observable acceptance scenario that an implementer or a later feature-audit can reuse. Do not turn the conclusion into a numeric score, an organizational sign-off, or a claim of measured usability.
