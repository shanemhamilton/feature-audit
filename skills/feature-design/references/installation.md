# Installation

Keep one maintained Git-backed copy. Installation does not start a design run or change global model, approval, or test policies. Run from the maintained skill directory:

```sh
python3 scripts/install.py --dry-run
python3 scripts/install.py --diff
python3 scripts/install.py --apply
python3 scripts/install.py --apply --update
```

Select a subset with `--harness codex claude agy`. Preview is the default. The installer copies to user-level discovery paths, refuses destination symlinks, treats identical content as a no-op, and requires `--update` to atomically replace differing regular directories (never use force-overwrite on symlinks). Use `--diff` to inspect added, removed, or modified files before updating, and `--home-dir` for an explicitly selected user home or isolated test fixture.

The installer does not elevate permissions. If denied, retain and Git-sync the skill, report blocked paths, and distinguish creation from activation. Start a new session or use supported refresh/discovery, then verify catalog presence. File presence alone does not establish that every running harness refreshed its catalog.

Invoke with `$feature-design` in Codex, `/feature-design` in Claude Code, or AGY's supported skill selector/invocation. Example downstream prompt after `feature-audit`:

> Use $feature-design on the stabilized reservation-changes flow. Excavate all screens and states, root out usability and clarity issues, stabilize design foundations, and deliver a verified polish or overhaul direction with before/after checks.

Discovery references checked 2026-10-26:

- Codex: https://learn.chatgpt.com/docs/build-skills
- Claude Code: https://code.claude.com/docs/en/skills
- Antigravity: https://www.antigravity.google/docs/skills
