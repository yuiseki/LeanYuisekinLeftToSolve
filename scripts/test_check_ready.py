import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_ready  # noqa: E402

MISSION = """# Mission p-M1: example

Problem: [p](../README.md)
Written: 2026-12-05 by the main agent
Status: {status}

## Goal

Something.
"""


def review(mhash, reviewer="independent reviewer", verdict="APPROVE"):
    return (
        "# Review of p-M1\n\n"
        "Mission: missions/M1.md\n"
        f"Mission hash: {mhash}\n"
        f"Reviewer: {reviewer}\n"
        f"Verdict: {verdict}\n"
    )


class CheckReadyTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "problems/p/missions").mkdir(parents=True)
        (self.root / "problems/p/reviews").mkdir(parents=True)
        self.mission = self.root / "problems/p/missions/M1.md"
        self.review = self.root / "problems/p/reviews/M1.md"

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, status, review_text=None):
        self.mission.write_text(MISSION.format(status=status))
        if review_text is not None:
            self.review.write_text(review_text)

    def current_hash(self):
        return check_ready.mission_hash(self.mission.read_text())

    def test_draft_without_review_passes(self):
        self.write("DRAFT")
        self.assertEqual(check_ready.check_repo(self.root), [])

    def test_ready_without_review_fails(self):
        self.write("READY")
        self.assertEqual(len(check_ready.check_repo(self.root)), 1)

    def test_ready_with_matching_review_passes(self):
        self.write("DRAFT")
        h = self.current_hash()
        self.write("READY", review(h))
        self.assertEqual(self.current_hash(), h)  # status change keeps the hash
        self.assertEqual(check_ready.check_repo(self.root), [])

    def test_self_review_fails(self):
        self.write("READY")
        self.review.write_text(review(self.current_hash(), reviewer="the main agent"))
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("author" in e for e in errs))

    def test_stale_review_fails(self):
        self.write("READY")
        self.review.write_text(review(self.current_hash()))
        self.mission.write_text(self.mission.read_text() + "\nEdited after review.\n")
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("hash" in e for e in errs))

    def test_non_approve_verdict_fails(self):
        self.write("READY")
        self.review.write_text(review(self.current_hash(), verdict="REVISE"))
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("Verdict" in e for e in errs))

    def test_missing_status_fails(self):
        self.mission.write_text("# Mission\n\nWritten: 2026-12-05 by the main agent\n")
        self.assertEqual(len(check_ready.check_repo(self.root)), 1)


if __name__ == "__main__":
    unittest.main()
