# Feature Audit

Feature Audit is a skill for Codex, Claude Code, and Antigravity. Point it at any product feature — UI flow, full-stack journey, API, async worker, or CLI. It maps real boundaries and double-mock test gaps, benchmarks against public UX and engineering standards, roots out verified defects to **stabilize the baseline first**, and **then improves** user effort, resilience, performance, and simplicity.

[Visit the site](https://shanemhamilton.github.io/feature-audit/) · [Read the audit workflow](skills/feature-audit/SKILL.md)

## Try it

Install in your project with the skills CLI.

```sh
npx skills add shanemhamilton/feature-audit --skill feature-audit
```

Update a Skills CLI install from the same project directory with `npx skills update feature-audit --project`. If you installed with `--global`, use `--global` in place of `--project`.

To install a user-level copy with Python, [download the skill ZIP](https://github.com/shanemhamilton/feature-audit/releases/latest/download/feature-audit.zip). Extract it, open the extracted `feature-audit` directory, and run `python3 scripts/install.py --dry-run` to preview the destinations. Use `--apply` to install, `--diff` to inspect changes, and `--apply --update` to upgrade a user-level copy installed with Python.

### Install or upgrade from a clone

Clone the repository and preview where the Python 3 installer would put the skill.

```sh
git clone https://github.com/shanemhamilton/feature-audit.git
cd feature-audit
python3 skills/feature-audit/scripts/install.py --dry-run
```

To install for Codex, run the following command. Use `--harness claude` or `--harness agy` for another host. Omit the option to install for all supported hosts.

```sh
python3 skills/feature-audit/scripts/install.py --apply --harness codex
```

To check and upgrade a user-level copy installed with Python, run the following commands.

```sh
python3 skills/feature-audit/scripts/install.py --diff
python3 skills/feature-audit/scripts/install.py --dry-run --update
python3 skills/feature-audit/scripts/install.py --apply --update
```

Start a new agent session in the project you want to audit. For a first audit in Codex, try this prompt.

> Use $feature-audit on reservation retries. Check what happens if the first reservation succeeds but the user never sees confirmation. Report findings only.

Or run the full stabilization and improvement loop:

> Use $feature-audit on reservation retries in harden mode (`stabilize` then `improve`). Fix confirmed defects with permanent regression tests first, then reduce user friction on recovery.

[Try the runnable reservation example](examples/reservation-retry/) to see a passing test miss a duplicate booking.

## Modes

| Mode | Purpose | Code / tracker writes |
|---|---|---|
| `audit` | Full cartography, dual benchmark, independent verification, and Stabilize -> Improve roadmap | Read-only |
| `track` | Auto-enabled when `.beads/` exists (unless report-only is requested); files atomic confirmed defects | Tracker writes only |
| `stabilize` | Fixes Wave 0/1 defects, closes observability blind spots, promotes `L3`/`L4` regression tests, re-walks unmasked paths | Source + tests + tracker |
| `improve` | Applies tactical improvements on a stable baseline with before/after delta proof (or hands off to `feature-design`) | Source + tests |
| `harden` | Runs `audit` -> `stabilize` to exit gate -> `improve` end to end | Source + tests + tracker |

## Design a feature before implementation

Use the companion [Feature Design skill](skills/feature-design/SKILL.md) to excavate an existing feature's UX surface (or design a greenfield flow), stabilize design foundations, choose Polish vs. Overhaul, inspect prototypes, and verify per-decision readiness. Feature Audit hands off structural flow or visual forks to Feature Design via a Design Handoff Packet, and Feature Design routes any newly uncovered upstream stability blockers back to Feature Audit. Install it separately with the skills CLI.

```sh
npx skills add shanemhamilton/feature-audit --skill feature-design
```

> Use $feature-design to redesign reservation changes. Show how someone checks the new time, corrects a mistake, and knows which reservation is confirmed.

## What you get

- **Full-feature cartography & dual benchmarks.** Maps all six surfaces (entry points, state invariants, cross-boundary seams, flag/actor matrix, double-mock test chasms, read-only live drift) alongside public UX and engineering criteria.
- **8 adversarial attack lenses.** Probes correctness/state, contracts/seams, reliability/recovery, data/caching, security/privacy, measured performance, observability/truthful metrics, and UX/accessibility across UI, full-stack, API, async, and CLI features.
- **L0–L4 verified evidence.** Separates hypotheses (`L0`), static traces (`L1`), and mocked unit controls (`L2`) from cross-boundary contract/replay fixtures (`L3`) and live runtime checks (`L4`), with fresh independent verification attempting to disprove every candidate.
- **Stabilize first.** Orders confirmed root-cause fixes into Wave 0/Wave 1, closes observability blind spots, promotes audit probes into permanent regression tests, and runs an unmasking re-walk.
- **Improve second.** Cuts unnecessary user/caller effort, strengthens error recovery, trims measured latency, simplifies dead paths, and emits `feature-design` handoff packets for structural redesigns.
- **Atomic tracking.** Auto-detects `.beads/` to file atomic root-cause beads with phase and boundary labels (or emits ready-to-file issue records when no tracker is present).

[Installation and updates](skills/feature-audit/references/installation.md) · [Model routing](skills/feature-audit/references/harness-profiles.md) · [Probe catalog](skills/feature-audit/references/probe-catalog.md) · [Stabilize and improve](skills/feature-audit/references/stabilize-and-improve.md) · [Evidence and filing](skills/feature-audit/references/evidence-and-beads.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE) · [Releases](https://github.com/shanemhamilton/feature-audit/releases)
