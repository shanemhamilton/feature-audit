# Feature Audit

Feature Audit is a skill for Codex, Claude Code, and Antigravity. Give it one product feature. It researches common pitfalls, defines what good looks like, and tests whether users can reach that outcome when things go wrong.

[Visit the site](https://shanemhamilton.github.io/feature-audit/) · [Read the audit workflow](skills/feature-audit/SKILL.md)

## Try it

Install in your project with the skills CLI.

```sh
npx skills add shanemhamilton/feature-audit --skill feature-audit
```

You can also [download the skill ZIP](https://github.com/shanemhamilton/feature-audit/releases/latest/download/feature-audit.zip). Extract it, open the extracted `feature-audit` directory, and run `python3 scripts/install.py --dry-run` to preview the destinations. Use `--apply` to install.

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

[Try the runnable reservation example](examples/reservation-retry/) to see a passing test miss a duplicate booking.

## Design a feature before implementation

Use the companion [Feature Design skill](skills/feature-design/SKILL.md) to choose a direction, inspect a prototype, and decide whether the design is ready to build. Install it separately with the skills CLI.

```sh
npx skills add shanemhamilton/feature-audit --skill feature-design
```

> Use $feature-design to redesign reservation changes. Show how someone checks the new time, corrects a mistake, and knows which reservation is confirmed.

## What you get

- **A benchmark for the feature.** Public research and platform guidance establish which pitfalls matter and what a good outcome looks like.
- **Evidence from the implementation.** The audit traces each important transition, exercises a control and a targeted failure, and checks the state a user or downstream service actually relies on.
- **Practical improvements.** Even when the task succeeds, the audit looks for unnecessary work or unclear feedback. You get a concrete change and a way to test whether it helps.
- **A prioritized result.** Each candidate gets an independent check. The report identifies confirmed defects, unresolved questions, and gaps in runtime coverage. With filing enabled, confirmed root causes go into the project's existing Beads tracker.

The coordinator handles direct checks itself, batches related verification, and uses stronger models for questions that need them. A report-only audit can run without Beads. Fixes and logging changes are opt-in.

[Installation and updates](skills/feature-audit/references/installation.md) · [Model routing](skills/feature-audit/references/harness-profiles.md) · [Evidence and filing](skills/feature-audit/references/evidence-and-beads.md)
