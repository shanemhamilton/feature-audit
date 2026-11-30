# Feature Cartography and Adversarial Probe Catalog

Use this catalog during **Map** and **Probe** to dig systematically through any feature, uncover hidden cross-boundary failures, and adapt checks to the feature's runtime shape.

## 1. Feature Cartography Checklist (6 surfaces)

Map these six surfaces before dispatching deep probes:

1. **All entry points:** Primary UI routes, secondary tabs/cards, deep links, OS shortcuts/intents, push/email notifications, public/internal APIs, webhooks, cron/scheduled jobs, and both legacy and v2/flag-gated paths.
2. **State machine & invariants:** Allowed states, transitions, concurrency/cancellation points, side effects, and the exact invariant that must hold at each handoff (and where the user or downstream consumer observes the result).
3. **Cross-boundary seams:** Client DTO <-> server response schemas, timeout/deadline/retry budgets across hops, cache/index writers <-> readers <-> invalidators, and auth/security rules <-> actual callers.
4. **Config, flag & actor matrix:** Feature flags off/default vs treatment, guest/anonymous vs signed-in, single-user vs multi-tenant/household/role boundaries, and first-run/empty vs populated/migrated records.
5. **Double-mock chasm map:** Explicitly list every seam where Producer unit tests mock the Consumer AND Consumer unit tests mock the Producer. These unverified seams are top-priority targets for `L3` paired contract/replay fixtures.
6. **Read-only live/telemetry drift & archaeology:** Recent `origin/<default>` changes, open PRs, existing open/closed tracker issues, and — when read-only access is authorized — deployed revision code/config, live sample schemas, error logs, and funnel/guardrail metrics. Never mutate live production state.

## 2. The 8-Lens Adversarial Probe Catalog

Select only the lenses that threaten this feature's invariants:

| Lens | What to attack | High-signal checks |
|---|---|---|
| **1. Correctness & State** | Races, stale closures, out-of-order async completion, cancellation leaks, duplicate submissions, boundary inputs | Complete an older request after a newer one; double-tap or retry after lost acknowledgement; test 0/1/max/unicode/malformed inputs |
| **2. Contracts & Seams** | Schema drift, omitted fields, enum/nullable mismatches, client vs server timeout mismatches, silent fallback masking | Export real producer output and decode/reduce through unmodified consumer code (`L3` seam fixture); compare client timeout budgets against server/upstream deadlines |
| **3. Reliability & Recovery** | Partial failures, mid-write interruption, offline/flaky network, permission denials, OS/tab backgrounding | Interrupt between commit and acknowledgement, then retry and read back stored rows; deny/revoke permissions mid-flow; verify error recovery keeps valid user input |
| **4. Data Integrity, Caching & Migration** | Cache-key/version mismatch, stale invalidation, write-once deadlocks, placeholder/sentinel values polluting stores, legacy record reads | Read back persisted records across reload; feed older supported schema versions to updated readers; verify invalidation triggers on mutation |
| **5. Security, Privacy & Governance** | IDOR/path traversal, missing auth/role/consent checks, client-only gating, storage/rule races, prompt/query injection, PII leaks | Probe cross-user/tenant identifiers and relative paths; test consent-off/revoked states across all entry paths; verify deletion/export covers all feature stores |
| **6. Performance & Resources** | Unbounded payloads, duplicate fetches, render/frame stalls, memory/handle leaks, hot-path blocking | Measure payload sizes, call counts, durations, or profiles on realistic fixtures; record exact measurements (label unmeasured suspicions as hypotheses) |
| **7. Observability & Truthful Metrics** | Silent failures, swallowed errors, missing correlation/stage logs, misleading guardrail/funnel metrics | Trace whether failures emit actionable, PII-free stage diagnostics; feed synthetic boundary cohorts (midnight boundaries, zero-start cohorts) into reporting queries |
| **8. UX, Accessibility & Friction** | Confusing labels, misleading affordances, lost context on retry, keyboard/screen-reader traps, dynamic text truncation, unnecessary steps | Walk the successful path action-by-action; verify contrast, touch targets, focus restoration, error announcements, and text scaling |

## 3. Feature-Type Adaptation Matrix

| Feature type | Primary entry points | Representative task | Preferred `L3` seam fixture | `L4` live target |
|---|---|---|---|---|
| **UI App (Web / Mobile)** | Screens, deep links, shortcuts, sheets, OS permissions | Complete core goal + recover from failure | Host DTO/ViewModel/reducer harness fed real serialized payloads | Browser (Playwright/DevTools) or queued simulator/device |
| **Full-Stack Cross-Repo** | Client UI + API/callable + DB/rules + background jobs | End-to-end write/read/render across client & backend | Exported backend response -> unmodified client parser + DB/rules emulator | Local stack / staging / queued device |
| **Backend API / Service** | HTTP/RPC endpoints, auth middleware, DB/external adapters | Validated request -> durable state change -> caller contract | HTTP/handler test against real DB/storage emulator + schema assertions | Live staging/local server |
| **Async Worker / Pipeline** | Queues, cron schedules, triggers, backfill/ETL jobs | Event enqueue -> idempotent processing -> downstream table/metrics | Replay harness with duplicate/out-of-order/older-schema events + query check | Worker runner / emulator / read-only metrics verify |
| **CLI / Library / SDK** | Commands, flags, env/config resolution, public functions | Run task across clean/dirty/error states and inspect exit/outputs | Subprocess/harness against isolated temp dirs, symlinks, and failing I/O | Real target shell/OS execution |
