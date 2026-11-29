# Installation

Keep one maintained Git-backed copy. Installation does not start an audit or change
global model, approval, or test policies. Run from the maintained skill directory:

```sh
python3 scripts/install.py --dry-run
python3 scripts/install.py --apply
```

Select a subset with `--harness codex claude agy`. Preview is the default. The installer
copies to user-level discovery paths, refuses different existing content or destination
symlinks, and treats identical content as a no-op. Review/reconcile differences explicitly
for updates; there is no force-overwrite option. Use `--home-dir` for an explicitly
selected user home or an isolated test fixture.

The installer does not elevate permissions. If denied, retain and Git-sync the skill,
report blocked paths, and distinguish creation from activation. Start a new session or
use supported refresh/discovery, then verify catalog presence. File presence alone does
not establish that every running harness refreshed its catalog.

Invoke with `$feature-audit` in Codex, `/feature-audit` in Claude Code, or AGY's supported
skill selector/invocation. An example request:

> Use feature-audit on product scanning. Use 20 investigators and 10 verifiers, file
> confirmed issues as beads, and improve diagnostic logging. Run renders and interactions
> on the local device. Keep product fixes in the backlog.

Discovery references checked 2026-10-26:

- Codex: https://learn.chatgpt.com/docs/build-skills
- Claude Code: https://code.claude.com/docs/en/skills
- Antigravity: https://www.antigravity.google/docs/skills
