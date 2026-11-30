# Feature Audit

Feature Audit is a skill for Codex, Claude Code, and Antigravity. Point it at any product feature — UI flow, full-stack journey, API, async worker, or CLI. It maps real boundaries and double-mock test gaps, benchmarks against public UX and engineering standards, roots out verified defects to **stabilize the baseline first**, and **then improves** user effort, resilience, performance, and simplicity.

[Visit the site](https://shanemhamilton.github.io/feature-audit/) · [Read the audit workflow](skills/feature-audit/SKILL.md)

## Try it

Install in your project with the skills CLI.

```sh
npx skills add shanemhamilton/feature-audit --skill feature-audit
```

You can also [download the skill ZIP](https://github.com/shanemhamilton/feature-audit/releases/latest/download/feature-audit.zip). Extract it, open the extracted `feature-audit` directory, and run `python3 scripts/install.py --dry-run` to preview the destinations. Use `--apply` to install, `--diff` to inspect changes, and `--apply --update` to upgrade an existing install safely.

### Install from a clone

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

Start a new agent session in the project you want to audit. For a first audit in Codex, try this prompt.

> Use $feature-audit on reservation retries. Check what happens if the first reservation succeeds but the user never sees confirmation. Report findings only.

Or run the full stabilization and improvement loop:

> Use $feature-audit on reservation retries in harden mode (`stabilize` then `improve`). Fix confirmed defects with permanent regression tests first, then reduce user friction on recovery.

[Try the runnable reservation example](examples/reservation-retry/) to see a passing test miss a duplicate booking.

## Design a feature before implementation

Use the companion [Feature Design skill](skills/feature-design/SKILL.md) to choose a direction, inspect a prototype, and decide whether a structural redesign is ready to build. Feature Audit hands off structural flow or visual forks to Feature Design with verified audit evidence and an observable acceptance bar. Install it separately with the skills CLI.

```sh
npx skills add shanemhamilton/feature-audit --skill feature-design
```

> Use $feature-design to redesign reservation changes. Show how someone checks the new time, corrects a mistake, and knows which reservation is confirmed.

## What you get

- **Full-feature cartography & dual benchmarks.** Maps every entry point, cross-boundary seam, flag/actor combination, and double-mock test chasm alongside public UX and engineering criteria.
- **L0–L4 verified evidence.** Demands paired cross-boundary contract/replay fixtures (`L3`) or live runtime checks (`L4`), with independent verification trying to disprove every defect candidate.
- **Stabilize first.** Orders confirmed root-cause fixes into Wave 0/Wave 1, closes observability blind spots, promotes audit probes into permanent regression tests, and runs an unmasking re-walk.
- **Improve second.** Cuts unnecessary user/caller effort, strengthens error recovery, trims measured latency, simplifies dead paths, and emits `feature-design` handoff packets for structural redesigns.
- **Atomic tracking.** Auto-detects `.beads/` to file atomic root-cause beads with phase and acceptance-boundary metadata (or emits ready-to-file issue records when no tracker is present).

[Installation and updates](skills/feature-audit/references/installation.md) · [Model routing](skills/feature-audit/references/harness-profiles.md) · [Probe catalog](skills/feature-audit/references/probe-catalog.md) · [Stabilize and improve](skills/feature-audit/references/stabilize-and-improve.md) · [Evidence and filing](skills/feature-audit/references/evidence-and-beads.md)
