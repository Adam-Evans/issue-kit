import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCANNER = Path(__file__).resolve().parents[1] / "skills/deslop/scripts/delta_scan.py"


class DeltaTest(unittest.TestCase):
    def test_working_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            def git(*args):
                subprocess.run(["git", *args], cwd=root, check=True)

            def scan(*args):
                output = subprocess.check_output(
                    [sys.executable, SCANNER, "--json", *args], cwd=root)
                return [(x["file"], x["line"]) for x in json.loads(output)["leftovers"]]

            git("init", "-q")
            (root / ".gitignore").write_text("ignored.py\n")
            (root / "edit.py").write_text("pass\n")
            git("add", ".")
            git("-c", "user.name=Test", "-c", "user.email=test@example.org",
                "commit", "-qm", "base")
            self.assertEqual(scan(), [])

            (root / "staged file.py").write_text("# TODO\n")
            git("add", "staged file.py")
            (root / "edit.py").write_text("pass\n# FIXME\n")
            (root / "new file.py").write_text("pass\n# TODO\n")
            (root / "large.py").write_text("# TODO" + " " * 512_000)
            (root / "ignored.py").write_text("# TODO\n")
            (root / "vendor").mkdir()
            (root / "vendor/lib.py").write_text("# TODO\n")
            (root / "link.py").symlink_to("ignored.py")
            expected = [("edit.py", 2), ("new file.py", 2), ("staged file.py", 1)]
            self.assertEqual(scan(), expected)
            self.assertEqual(scan("--include-vendor"), expected + [("vendor/lib.py", 1)])
