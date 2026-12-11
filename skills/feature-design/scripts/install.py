#!/usr/bin/env python3
"""Preview, diff, install, or safely update this skill without overwriting symlinks."""

import argparse
import hashlib
import os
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


def diff_manifests(expected, current):
    added = sorted(path for path in expected if path not in current)
    removed = sorted(path for path in current if path not in expected)
    modified = sorted(
        path for path in expected if path in current and expected[path] != current[path]
    )
    return added, removed, modified


def print_diff_lines(added, removed, modified):
    for path in added:
        print(f"  + {path}")
    for path in removed:
        print(f"  - {path}")
    for path in modified:
        print(f"  ~ {path}")


def remove_path(path):
    if path.is_symlink() or (path.exists() and not path.is_dir()):
        path.unlink()
    elif path.exists():
        shutil.rmtree(path)


def install_new(source, destination, expected):
    destination.parent.mkdir(parents=True, exist_ok=True)
    # copytree creates exclusively; a competing installer cannot be overwritten.
    # Stage the content first so denied writes do not leave a partial skill.
    with tempfile.TemporaryDirectory(prefix=".feature-design-", dir=destination.parent) as staging:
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
            remove_path(destination)
            raise


def atomic_update(source, destination, expected):
    backup_parent = Path(
        tempfile.mkdtemp(prefix=f".{source.name}-backup-", dir=destination.parent)
    )
    backup = backup_parent / source.name
    try:
        with tempfile.TemporaryDirectory(prefix=".feature-design-", dir=destination.parent) as staging:
            copy = Path(staging) / source.name
            shutil.copytree(source, copy)
            if manifest(copy) != expected:
                raise ValueError("Staged copy did not match the source")
            # Keep the staged directory identity so rollback only moves our copy.
            staged = copy.stat()
            try:
                destination.rename(backup)
                copy.rename(destination)
                if manifest(destination) != expected:
                    raise ValueError("Updated copy did not match the source")
            except (Exception, KeyboardInterrupt) as err:
                if backup.exists():
                    try:
                        if destination.exists() or destination.is_symlink():
                            if not os.path.samestat(staged, destination.lstat()):
                                raise FileExistsError(f"Another path occupies {destination}")
                            destination.rename(copy)
                        backup.rename(destination)
                    except (Exception, KeyboardInterrupt) as rollback_err:
                        if backup.exists():
                            raise OSError(
                                f"Rollback failed. Backup preserved at {backup}. {rollback_err}"
                            ) from err
                raise
            shutil.rmtree(backup_parent)
    finally:
        if not backup.exists() and backup_parent.exists():
            shutil.rmtree(backup_parent)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="Install missing copies (or update with --update)")
    mode.add_argument("--dry-run", action="store_true", help="Preview only (default)")
    mode.add_argument("--diff", action="store_true", help="Show file differences against installed copies")
    parser.add_argument(
        "--update",
        action="store_true",
        help="Allow replacing differing regular installed copies (atomic swap)",
    )
    parser.add_argument("--harness", nargs="+", choices=LOCATIONS, default=list(LOCATIONS))
    parser.add_argument("--home-dir", type=Path, default=Path.home())
    args = parser.parse_args()

    source = Path(__file__).resolve().parents[1]
    home = args.home_dir.expanduser().resolve()
    if not (source / "SKILL.md").is_file() or source.name != "feature-design":
        parser.error("Run the installer from a complete feature-design skill")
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
                if not exists:
                    backups = [
                        str(directory / source.name)
                        for directory in sorted(destination.parent.glob(f".{source.name}-backup-*"))
                        if not directory.is_symlink()
                        and not (directory / source.name).is_symlink()
                        and (directory / source.name).is_dir()
                    ]
                    if backups:
                        raise ValueError(
                            f"Missing {destination}. Found backups at {', '.join(backups)}. "
                            "If no update is running, inspect the backups and restore the original before retrying."
                        )
                current = manifest(destination) if exists else None
                differs = exists and current != expected
                if differs and not args.diff and not args.update:
                    raise ValueError(
                        f"Different existing content; pass --diff to inspect or --update to replace: {destination}"
                    )
                targets.append((destination, exists, current, differs))
    except (OSError, ValueError) as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
        return 1

    failed = False
    for destination, exists, current, differs in targets:
        if args.diff:
            if not exists:
                print(f"MISSING: {destination}")
            elif not differs:
                print(f"IDENTICAL: {destination}")
            else:
                added, removed, modified = diff_manifests(expected, current)
                print(f"DIFF: {destination} (+{len(added)} -{len(removed)} ~{len(modified)})")
                print_diff_lines(added, removed, modified)
            continue

        if exists and not differs:
            print(f"UNCHANGED: {destination}")
        elif exists and differs:
            added, removed, modified = diff_manifests(expected, current)
            if not args.apply:
                print(f"WOULD UPDATE: {destination} (+{len(added)} -{len(removed)} ~{len(modified)})")
                print_diff_lines(added, removed, modified)
            else:
                try:
                    atomic_update(source, destination, expected)
                    print(f"UPDATED: {destination}")
                except (OSError, ValueError) as error:
                    failed = True
                    print(f"BLOCKED: {destination}: {error}", file=sys.stderr)
        elif not args.apply:
            print(f"WOULD INSTALL: {destination}")
        else:
            try:
                install_new(source, destination, expected)
                print(f"INSTALLED: {destination}")
            except (OSError, ValueError) as error:
                failed = True
                print(f"BLOCKED: {destination}: {error}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
