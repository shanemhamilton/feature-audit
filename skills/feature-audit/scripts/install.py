#!/usr/bin/env python3
"""Preview or install this skill without overwriting existing skills."""

import argparse
import hashlib
from pathlib import Path
import shutil
import sys
import tempfile


LOCATIONS = {
    "codex": (".agents/skills",),
    "claude": (".claude/skills",),
    "agy": (".gemini/config/skills", ".gemini/antigravity-cli/skills"),
}


def manifest(root):
    if root.is_symlink() or not root.is_dir():
        raise ValueError(f"Not a real skill directory: {root}")
    result = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Refusing symlink: {path}")
        if path.is_dir():
            continue
        if not path.is_file():
            raise ValueError(f"Not a regular file: {path}")
        result[str(path.relative_to(root))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def check_parents(destination, home):
    for parent in destination.parents:
        if parent == home:
            break
        if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
            raise ValueError(f"Refusing non-directory or symlink parent: {parent}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="Install missing copies")
    mode.add_argument("--dry-run", action="store_true", help="Preview only (default)")
    parser.add_argument("--harness", nargs="+", choices=LOCATIONS, default=list(LOCATIONS))
    parser.add_argument("--home-dir", type=Path, default=Path.home())
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1]
    home = args.home_dir.expanduser().resolve()
    if not (source / "SKILL.md").is_file() or source.name != "feature-audit":
        parser.error("Run the installer from a complete feature-audit skill")
    if not home.is_dir():
        parser.error("The selected home directory must exist")

    try:
        expected = manifest(source)
        targets = []
        for harness in dict.fromkeys(args.harness):
            for relative in LOCATIONS[harness]:
                destination = home / relative / source.name
                check_parents(destination, home)
                exists = destination.exists() or destination.is_symlink()
                if exists and manifest(destination) != expected:
                    raise ValueError(f"Different existing content; reconcile manually: {destination}")
                targets.append((destination, exists))
    except (OSError, ValueError) as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
        return 1

    failed = False
    for destination, exists in targets:
        if exists:
            print(f"UNCHANGED: {destination}")
        elif not args.apply:
            print(f"WOULD INSTALL: {destination}")
        else:
            try:
                destination.parent.mkdir(parents=True, exist_ok=True)
                # copytree creates exclusively; a competing installer cannot be overwritten.
                # Stage the content first so denied writes do not leave a partial skill.
                with tempfile.TemporaryDirectory(prefix=".feature-audit-", dir=destination.parent) as staging:
                    copy = Path(staging) / source.name
                    shutil.copytree(source, copy)
                    # mkdir reserves the destination exclusively. Copy only after reservation.
                    destination.mkdir()
                    try:
                        for path in copy.iterdir():
                            shutil.move(str(path), str(destination / path.name))
                        if manifest(destination) != expected:
                            raise ValueError("Installed copy did not match the source")
                    except Exception:
                        shutil.rmtree(destination)
                        raise
                print(f"INSTALLED: {destination}")
            except (OSError, ValueError) as error:
                failed = True
                print(f"BLOCKED: {destination}: {error}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
