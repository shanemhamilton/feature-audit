# Installation and Updates

Keep one maintained Git-backed copy. Installation does not start an audit or change global model, approval, or test policies. Run from the maintained skill directory:

```sh
python3 scripts/install.py --dry-run
python3 scripts/install.py --apply
```

To inspect or upgrade existing user-level installs:

```sh
python3 scripts/install.py --diff
python3 scripts/install.py --dry-run --update
python3 scripts/install.py --apply --update
```

Select a subset with `--harness codex claude agy`. Preview (`--dry-run`) is the default. The installer copies to user-level discovery paths, refuses symlinks (both symlink targets and symlinked files/parents), treats identical content as a no-op, and blocks differing directories unless `--update` is passed (which performs an atomic staged swap with rollback on error). Use `--home-dir` for an explicitly selected user home or an isolated test fixture.

The installer does not elevate permissions. If denied, retain and Git-sync the skill, report blocked paths, and distinguish creation from activation. Start a new session or use supported refresh/discovery, then verify catalog presence. File presence alone does not establish that every running harness refreshed its catalog.

Invoke with `$feature-audit` in Codex, `/feature-audit` in Claude Code, or AGY's supported skill selector/invocation. Example requests:

- **Audit and file atomic issues (risk-sized staffing):**

  > Use $feature-audit on product scanning. Size staffing to risk, run L3 seam checks locally and use the project's device queue only where needed, file confirmed stabilization defects as atomic beads, and list improvements separately.

- **Stabilize and then improve a feature:**

  > Use $feature-audit on checkout retries in harden mode (`stabilize` then `improve`). Root out and fix confirmed stability defects with permanent regression tests, then reduce user friction on the stabilized flow.

Discovery references checked 2026-10-26:

- Codex: https://learn.chatgpt.com/docs/build-skills
- Claude Code: https://code.claude.com/docs/en/skills
- Antigravity: https://www.antigravity.google/docs/skills
