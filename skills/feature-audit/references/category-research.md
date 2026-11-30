# Research the feature category

Establish what good looks like — and how this category commonly fails in production — before judging the implementation. Use public evidence. This pass belongs in every feature audit and usually fits in the coordinator's work. Reuse an existing sourced benchmark after checking that its sources still apply to this audience, platform, architecture, and task. Private customer records are unnecessary.

## Build a dual benchmark (UX + Engineering)

1. **Describe the category in generic terms** by task and failure mode, such as *recovering a draft after connectivity loss*, *idempotent payment/booking retries*, or *camera preview readiness and barcode lookup*. Keep internal feature names, logs, and user details out of search queries.
2. **Research both dimensions:**
   - **UX, accessibility & domain rules:** Where do users get stuck or lose confidence, and what observable interaction makes the task succeed? Prefer usability research (e.g., GOV.UK, Baymard, NN/g), WCAG 2.2 / Apple HIG / Android accessibility guidance, and domain/regulatory rules (e.g., FDA labeling, GDPR consent).
   - **Engineering & reliability failure modes:** What technical pitfalls break this category under load, retries, concurrency, schema drift, or abuse? Prefer official platform/API docs (e.g., AVFoundation, HTTP idempotency, OWASP) and documented postmortems.
3. **Calibrate claims to source strength:** Independent studies or specifications support recurring failure modes or required semantics; a single product or postmortem illustrates one design choice or hazard; a platform recommendation holds within its scope. Open underlying sources and verify context. If sources conflict, record the tradeoff that applies here.
4. **Select decisive criteria:** Choose the few UX and engineering criteria that would materially change the audit. Give each a source link, specific pitfall, positive outcome, and discriminating check. Stop searching once additional sources repeat the same criteria. If public research is unavailable, label remaining criteria **provisional**, continue, and disclose the gap.

## Apply the benchmark in the scan

Attach each benchmark criterion to a `coverage.md` row before dispatching probes. Record whether the assessed feature **meets it**, **misses it**, or **needs evidence**.

Report the main pitfalls beside what good looks like, the source, and what the feature actually did. Separate a verified defect (violated contract, lost data, blocked journey, broken accessibility) from an improvement opportunity or convention difference. Independently verify defect candidates before filing or fixing.
