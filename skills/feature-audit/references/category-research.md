# Research the feature category

Establish what good looks like for this kind of feature before judging the implementation.
Use public evidence. This pass belongs in every feature audit and usually fits in the
coordinator's work. Reuse an existing sourced benchmark after checking that its sources
still apply to this audience, platform and task. Access to private customer records is
unnecessary.

## Build a short benchmark

1. Describe the category in generic terms, such as recovering a draft after connectivity
   loss or choosing an appointment across time zones. Search by task and failure mode.
   Keep internal feature names, logs, and user details out of search queries.
2. Find sources that answer both questions: where do users commonly run into trouble,
   and what observable behavior makes the task work well? Prefer published usability
   research for patterns, current platform guidance or applicable standards for
   expectations, and documented implementations for examples. Public firsthand accounts
   can reveal a failure mode. Open the underlying source and check its context.
3. Match the strength of each claim to the evidence. Independent reports or a relevant
   study can support a recurring pain point. A syndicated account is one observation.
   One product's design illustrates a choice. A platform recommendation supports a
   criterion within its scope. Neither establishes prevalence. If sources disagree,
   identify the condition or tradeoff that matters here.
4. Select the few criteria that would materially change the audit. Give each a source
   link, a specific pitfall, a positive user outcome, and a discriminating check.
   Stop looking when additional examples repeat the same criteria. If public research
   is unavailable, use any applicable sourced material already on hand and label
   remaining criteria provisional. Continue the audit and disclose the gap.

## Use the benchmark in the scan

Attach each applicable criterion to a journey or coverage row before dispatch. Record
whether the assessed feature meets it, misses it, or still needs evidence. For example,
a scheduling audit might ask whether a traveler can identify an appointment's time
zone before confirming, then reopen the appointment from another zone and verify the
intended instant. This illustrates a testable criterion; establish its relevance from
the sources for the actual audit.

Report the main pitfalls beside what good looks like, the source, and what happened
in the assessed feature. Distinguish an observed defect with established impact from a
design opportunity or a difference in convention. Independently verify defect candidates
before filing. Keep other opportunities in the report unless the user requests tracking.
