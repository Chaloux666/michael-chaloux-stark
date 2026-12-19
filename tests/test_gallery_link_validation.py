"""Regression checks for authored gallery links through the CLI entry point."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "validate_gallery.py"


class GalleryLinkValidationTests(unittest.TestCase):
    def verify(self, link):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            tools = root / "tools"
            tools.mkdir()
            target = tools / SCRIPT.name
            shutil.copyfile(SCRIPT, target)

            gallery = root / "research" / "gallery"
            projects, graphics = gallery / "projects", gallery / "graphics"
            projects.mkdir(parents=True)
            graphics.mkdir()
            for name in ("charts", "frontier-results"):
                (gallery / f"{name}.json").write_text("{}", encoding="utf-8")
            (gallery / "README.md").write_text(link, encoding="utf-8")
            for prefix, limit in (("F", 20), ("Q", 52), ("N", 8)):
                for i in range(1, limit + 1):
                    identifier = f"{prefix}{i:02d}"
                    (projects / f"{identifier}.md").write_text(
                        "[index](../README.md)\n" * 4, encoding="utf-8"
                    )
                    (graphics / f"{identifier}.svg").write_text("<svg/>", encoding="utf-8")
            run = subprocess.run(
                [sys.executable, "-B", str(target)],
                capture_output=True, text=True, timeout=30,
            )
            self.assertFalse(run.stderr, run.stderr)
            return run.returncode, json.loads(run.stdout)

    def test_empty_and_whitespace_targets_refused(self):
        for text in ("[empty]()", "[blank](   )", "[angles](<>)"):
            with self.subTest(text=text):
                code, receipt = self.verify(text)
                self.assertEqual(code, 1)
                self.assertEqual(receipt["errors"], ["empty link target: research/gallery/README.md"])

    def test_anchor_and_local_file_remain_valid(self):
        code, receipt = self.verify("[anchor](#fragment) [page](projects/F01.md)")
        self.assertEqual(code, 0)
        self.assertEqual(receipt["errors"], [])
        self.assertEqual(receipt["local_links_checked"], 321)

    def test_code_examples_are_not_markdown_links(self):
        code, receipt = self.verify(
            "```python\nDEMO['adjoint']()\n```\n"
            "~~~text\n[not a link]()\n~~~\n"
            "Inline `DEMO['atlas']()` and [index](projects/F01.md)"
        )
        self.assertEqual(code, 0)
        self.assertEqual(receipt["errors"], [])
        self.assertEqual(receipt["local_links_checked"], 321)

    def test_missing_local_target_refused_with_receipt(self):
        code, receipt = self.verify("[missing](absent.md)")
        self.assertEqual(code, 1)
        self.assertEqual(receipt["errors"], ["broken local link: research/gallery/README.md -> absent.md"])


if __name__ == "__main__":
    unittest.main()
