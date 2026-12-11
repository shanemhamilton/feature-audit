from itertools import product
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


SKILLS = Path(__file__).resolve().parents[1] / "skills"
INSTALLERS = ("feature-audit", "feature-design")


class InstallerUpdateTests(unittest.TestCase):
    def test_interrupt_restores_original_install(self):
        rename = Path.rename
        for name, step, moment in product(INSTALLERS, ("backup", "activate"), ("before", "after")):
            with self.subTest(skill=name, step=step, moment=moment), tempfile.TemporaryDirectory() as fixture:
                source = SKILLS / name
                installer = runpy.run_path(str(source / "scripts" / "install.py"))
                manifest = installer["manifest"]
                destination = Path(fixture) / name
                destination.mkdir()
                (destination / "SKILL.md").write_text("original\n")
                original = manifest(destination)

                def interrupt(path, target):
                    if step == "backup":
                        selected = path == destination and target.parent.name.startswith(f".{name}-backup-")
                    else:
                        selected = target == destination and not path.parent.name.startswith(f".{name}-backup-")
                    if selected and moment == "before":
                        raise KeyboardInterrupt
                    result = rename(path, target)
                    if selected and moment == "after":
                        raise KeyboardInterrupt
                    return result

                with patch.object(Path, "rename", interrupt), self.assertRaises(KeyboardInterrupt):
                    installer["atomic_update"](source, destination, manifest(source))

                self.assertTrue(destination.is_dir(), "original install vanished")
                self.assertEqual(manifest(destination), original)
                self.assertEqual(sorted(destination.parent.iterdir()), [destination])

    def test_rollback_preserves_another_install_and_reports_backup(self):
        rename = Path.rename
        for name in INSTALLERS:
            with self.subTest(skill=name), tempfile.TemporaryDirectory() as fixture:
                source = SKILLS / name
                installer = runpy.run_path(str(source / "scripts" / "install.py"))
                destination = Path(fixture) / name
                destination.mkdir()
                (destination / "SKILL.md").write_text("original\n")

                def occupy(path, target):
                    if target == destination and not target.exists():
                        target.mkdir()
                        (target / "SKILL.md").write_text("another install\n")
                    return rename(path, target)

                with patch.object(Path, "rename", occupy), self.assertRaises(OSError) as error:
                    installer["atomic_update"](source, destination, installer["manifest"](source))

                backups = list(destination.parent.glob(f".{name}-backup-*/{name}"))
                self.assertEqual(len(backups), 1)
                self.assertIn(f"Backup preserved at {backups[0]}", str(error.exception))
                self.assertEqual((backups[0] / "SKILL.md").read_text(), "original\n")
                self.assertEqual((destination / "SKILL.md").read_text(), "another install\n")

    def test_missing_install_reports_backup_before_installing(self):
        for name in INSTALLERS:
            with self.subTest(skill=name), tempfile.TemporaryDirectory() as fixture:
                root = Path(fixture).resolve() / ".agents" / "skills"
                backup = root / f".{name}-backup-interrupted" / name
                backup.mkdir(parents=True)
                (backup / "SKILL.md").write_text("original\n")
                script = SKILLS / name / "scripts" / "install.py"

                result = subprocess.run(
                    [sys.executable, str(script), "--home-dir", fixture, "--harness", "codex", "--apply", "--update"],
                    capture_output=True, text=True,
                )

                self.assertEqual(result.returncode, 1, result)
                self.assertIn(str(backup), result.stderr)
                self.assertEqual((backup / "SKILL.md").read_text(), "original\n")
                self.assertFalse((root / name).exists())


if __name__ == "__main__":
    unittest.main()
