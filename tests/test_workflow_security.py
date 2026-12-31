import unittest
from lab.workflow_security import check_text

BASE = """name: Reference CI
on: [push, pull_request]
permissions:
  contents: read
jobs:
  verify:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683
        with:
          persist-credentials: false
      - run: python -m unittest discover
      - uses: actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02
"""

class WorkflowGuardTests(unittest.TestCase):
    def test_pinned_minimal_permissions_pass(self):
        self.assertEqual(check_text("test.yml", BASE), [])
    def test_mutable_action_tag_rejected(self):
        self.assertIn("mutable or unsupported action reference", str(check_text("test.yml", BASE.replace("11bd71901bbe5b1630ceea73d27597364c9af683", "v4"))))
    def test_checkout_credentials_must_be_disabled(self):
        self.assertIn("checkout must set persist-credentials: false", check_text("test.yml", BASE.replace("persist-credentials: false", "fetch-depth: 1")))
    def test_reject_write_permissions(self):
        self.assertIn("write permission requires separate release review", check_text("test.yml", BASE.replace("contents: read", "contents: write")))
    def test_reject_pull_request_target(self):
        self.assertIn("unsafe pull_request_target trigger", check_text("test.yml", BASE.replace("push, pull_request", "pull_request_target")))
    def test_other_action_must_be_pinned(self):
        self.assertIn("mutable or unsupported action reference", str(check_text("test.yml", BASE.replace("ea165f8d65b6e75b540449e92b4886f43607fa02", "v4"))))

    def test_browser_requires_hash_locked_dependencies(self):
        workflow = BASE + "      - run: python3 -m playwright install chromium\n"
        self.assertIn("Playwright browser jobs must install the hash-locked requirements", check_text("browser.yml", workflow))

    def test_browser_accepts_documented_lock_install(self):
        workflow = BASE + (
            "      - run: python3 -m pip install --only-binary=:all: --require-hashes -r ci-browser-linux-x64.lock\n"
            "      - run: python3 -m playwright install chromium\n"
        )
        self.assertEqual(check_text("browser.yml", workflow), [])
        without_hashes = workflow.replace("--require-hashes ", "")
        self.assertIn("Playwright browser jobs must install the hash-locked requirements", check_text("browser.yml", without_hashes))

    def test_direct_install_rejected_even_if_lock_is_present(self):
        workflow = BASE + (
            "      - run: python3 -m pip install --only-binary=:all: --require-hashes -r ci-browser-linux-x64.lock\n"
            "      - run: python3 -m pip install playwright==1.66.0\n"
            "      - run: python3 -m playwright install chromium\n"
        )
        self.assertIn("direct Playwright installation bypasses the browser lock", check_text("browser.yml", workflow))


if __name__ == "__main__":
    unittest.main()
