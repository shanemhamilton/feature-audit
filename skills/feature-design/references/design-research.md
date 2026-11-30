# Research and precedents

Use the closest relevant source to sharpen a design decision. An example from another product supplies a hypothesis until exercised in this feature's context.

## What good design entails

| Design decision | Research and practical application |
| --- | --- |
| **Which problem and solution deserve investment?** | Explore the problem, compare plausible solutions, and use small prototypes to learn what to keep. Ask what observation would change your direction. [Design Council’s Framework for Innovation](https://www.designcouncil.org.uk/resources/framework-for-innovation/) |
| **Is the interface intuitive and forgiving?** | Keep system status visible, match the user's real-world language, favor recognition over recall, prevent errors before they happen, and support recovery without punishment. [NN/g 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) |
| **How much should show up front?** | Keep the primary 80% path calm and obvious; move rare, complex, or advanced controls behind clear secondary disclosure so power does not clutter comprehension. [NN/g Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/) |
| **What should stand out?** | Choose a typographic hierarchy that fits the work. Carbon distinguishes type for concentrated product work from expressive type for editorial settings. Test real content at target size to confirm decision values win attention. [IBM Carbon typography](https://carbondesignsystem.com/elements/typography/overview/) |
| **Does the composition hold together?** | Use alignment and grouping to reveal relationships. Re-check hierarchy when text grows or reading direction changes, and strip ornament that competes with action. [Apple layout](https://developer.apple.com/design/human-interface-guidelines/layout) and [Apple typography](https://developer.apple.com/design/human-interface-guidelines/typography) |
| **Does feedback clarify state and motion help orientation?** | Acknowledge actions promptly, explain transitions through purposeful spatial continuity rather than decorative lag, and honor reduced-motion preferences. [Apple feedback](https://developer.apple.com/design/human-interface-guidelines/feedback), [Apple motion](https://developer.apple.com/design/human-interface-guidelines/motion), and [Material 3 motion](https://m3.material.io/styles/motion/overview) |
| **Who can perceive and operate it?** | Identify applicable WCAG criteria for web or platform unit guidance for native apps before claiming conformance. Specify how someone finds, reaches, operates, and confirms the action; verify runtime behavior when available. [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [Android accessibility](https://developer.android.com/design/ui/mobile/guides/foundations/accessibility), and [Apple accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) |
| **What shows people understand?** | Give a likely user a believable goal without naming the control. Observe first action, hesitation, recovery, and completion recognition. Walk the same scenario during critique and report it honestly as expert inspection. [GOV.UK moderated usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) |

## What exemplary features do at the moment of decision

**Correct a consequential answer.** The UK Carer’s Allowance team observed people retracing an application before submitting. Its summary let them change one answer and return directly to review. Transfer this when confidence spans several entries; for a single reversible preference, a review step adds friction. Test changing one field from summary and verify focus and remaining values survive. [Firsthand service case study](https://dwpdigital.blog.gov.uk/2016/07/08/a-live-service-is-not-the-end-of-the-story/) and [GOV.UK check answers pattern](https://design-system.service.gov.uk/patterns/check-answers/)

**See the difference while editing.** In Apple Photos, someone can compare an edit with the original in place and revert after saving — the object itself supplies feedback. Transfer in-place comparison to editing tasks, avoiding hidden gestures for unfamiliar audiences. Test toggling between states at the same scale and finding the equivalent control across input methods. [Apple Photos editing and reversion](https://support.apple.com/en-nz/guide/iphone/iph2413db0ab/ios)

**Know who sees a draft.** GitHub keeps pending review comments visible only to the reviewer until submission, letting people batch related feedback before notifying the author. Batching fits cohesive sets; immediacy fits urgent single actions. Inspect before-and-after states to verify what on screen tells the sender who can see the work right now. [GitHub pull request review quickstart](https://docs.github.com/en/pull-requests/get-started/reviewing-pull-requests-quickstart)

## Research hygiene and source-strength rules

- **Search generically:** Describe the interaction pattern and failure mode without internal feature names, proprietary code, logs, or user data.
- **Match claim strength to source:** Empirical usability research or platform standards support general criteria within their scope; a single product example illustrates a concrete hypothesis rather than universal proof.
- **Convert lessons into checks:** Turn at least one precedent insight into an observable test before drawing, and stop searching once sources repeat the same criteria.
