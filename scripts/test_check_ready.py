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


def review(
    mhash,
    reviewer="independent reviewer (model X, session Y)",
    verdict="APPROVE",
    date="2026-12-05",
    mission_ref="missions/M1.md",
    scope="Read the mission, brief, and cited arXiv paper v2.",
    findings="1. Openness: sound, verified against primary source.\n2. Reduction: sound.",
    required_changes="",
):
    parts = [
        "# Review of p-M1\n",
        f"Mission: {mission_ref}",
        f"Mission hash: {mhash}",
        f"Reviewer: {reviewer}",
        f"Date: {date}",
        f"Verdict: {verdict}",
        "",
        "## Scope of the review",
        "",
        scope,
        "",
        "## Findings",
        "",
        findings,
    ]
    if required_changes:
        parts.extend(["", "## Required changes (if REVISE or REJECT)", "", required_changes])
    return "\n".join(parts) + "\n"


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
        return check_ready.mission_hash_for_path(self.mission)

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

    def test_body_status_line_edit_invalidates_hash(self):
        """Adding a `Status:` line in the body must NOT be ignored by mission_hash."""
        self.write("READY")
        h = self.current_hash()
        self.review.write_text(review(h))
        self.mission.write_text(
            self.mission.read_text() + "\nStatus: smuggled body change\n"
        )
        self.assertNotEqual(self.current_hash(), h)
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("hash" in e for e in errs))

    def test_duplicate_status_header_bypass_fails(self):
        self.mission.write_text(
            "# Mission p-M1\n\n"
            "Written: 2026-12-05 by the main agent\n"
            "Status: DRAFT\n"
            "Status: READY\n\n"
            "## Goal\n\nSomething.\n"
        )
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("duplicate Status" in e for e in errs))

    def test_duplicate_verdict_header_bypass_fails(self):
        self.write("READY")
        rtext = review(self.current_hash())
        rtext = rtext.replace("Verdict: APPROVE", "Verdict: APPROVE\nVerdict: REJECT", 1)
        self.review.write_text(rtext)
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("duplicate Verdict" in e for e in errs))

    def test_unknown_status_token_fails(self):
        self.write("REDY")
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("unknown Status" in e for e in errs))

    def test_non_approve_verdict_fails_for_ready(self):
        self.write("READY")
        self.review.write_text(review(self.current_hash(), verdict="REVISE"))
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("Verdict" in e for e in errs))

    def test_draft_with_revise_review_and_open_changes_passes(self):
        self.write("DRAFT")
        self.review.write_text(
            review(
                self.current_hash(),
                verdict="REVISE",
                required_changes="1. Fix the reduction direction.",
            )
        )
        self.assertEqual(check_ready.check_repo(self.root), [])

    def test_approve_with_open_required_changes_fails(self):
        self.write("READY")
        self.review.write_text(
            review(
                self.current_hash(),
                verdict="APPROVE",
                required_changes="1. Unresolved defect in Task 2.",
            )
        )
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("still lists open items" in e for e in errs))

    def test_placeholder_review_sections_fail(self):
        self.write("READY")
        self.review.write_text(
            review(
                self.current_hash(),
                scope="<What was read: the mission, the brief>",
                findings="pass",
            )
        )
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("Scope of the review" in e for e in errs))
        self.assertTrue(any("Findings" in e for e in errs))

    def test_placeholder_reviewer_and_date_fail(self):
        self.write("READY")
        self.review.write_text(
            review(
                self.current_hash(),
                reviewer="<agent or person>",
                date="<YYYY-MM-DD>",
            )
        )
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("placeholder" in e for e in errs))
        self.assertTrue(any("YYYY-MM-DD" in e for e in errs))

    def test_orphan_review_fails(self):
        self.write("DRAFT")
        orphan = self.root / "problems/p/reviews/M99.md"
        orphan.write_text(review("0" * 64, mission_ref="missions/M99.md"))
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("orphan review" in e for e in errs))

    def test_ledger_ready_without_ready_mission_fails(self):
        self.write("DRAFT")
        (self.root / "PROBLEMS.md").write_text(
            "# Problem ledger\n\n"
            "| Id | Problem | Area | Math status | Our state | Notes |\n"
            "|---|---|---|---|---|---|\n"
            "| [p](problems/p/) | Example | math | open | READY | one mission |\n"
        )
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("PROBLEMS.md" in e and "no valid READY/ACTIVE mission" in e for e in errs))

    def test_ledger_ready_with_valid_ready_mission_passes(self):
        self.write("DRAFT")
        h = self.current_hash()
        self.write("READY", review(h))
        (self.root / "PROBLEMS.md").write_text(
            "# Problem ledger\n\n"
            "| Id | Problem | Area | Math status | Our state | Notes |\n"
            "|---|---|---|---|---|---|\n"
            "| [p](problems/p/) | Example | math | open | READY | one mission |\n"
        )
        self.assertEqual(check_ready.check_repo(self.root), [])

    def test_dependent_readme_edit_invalidates_approval(self):
        readme = self.root / "problems/p/README.md"
        readme.write_text("# Problem p\n\nConjecture: X <= 3.\n")
        self.write("DRAFT")
        h = self.current_hash()
        self.write("READY", review(h))
        self.assertEqual(check_ready.check_repo(self.root), [])
        readme.write_text("# Problem p\n\nConjecture: X <= 4.\n")
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("hash" in e for e in errs))

    def test_linked_approaches_edit_invalidates_approval_but_status_md_does_not(self):
        approaches = self.root / "problems/p/approaches.md"
        status_md = self.root / "problems/p/status.md"
        approaches.write_text("# Approaches\n\nUse bound A.\n")
        status_md.write_text("# Status\n\nInitial.\n")
        mission_with_links = (
            MISSION.format(status="READY")
            + "\nSee [../approaches.md](../approaches.md) and [../status.md](../status.md).\n"
        )
        self.mission.write_text(mission_with_links)
        h = self.current_hash()
        self.review.write_text(review(h))
        self.assertEqual(check_ready.check_repo(self.root), [])

        # Progress log updates in status.md must NOT invalidate approval.
        status_md.write_text("# Status\n\nInitial.\n2026-12-06: Pilot started.\n")
        self.assertEqual(check_ready.check_repo(self.root), [])

        # Editing linked mathematical document approaches.md MUST invalidate approval.
        approaches.write_text("# Approaches\n\nUse weakened bound B.\n")
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("hash" in e for e in errs))

    def test_direct_active_without_review_fails(self):
        self.write("ACTIVE")
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("ACTIVE without a review" in e for e in errs))

    def test_approved_ready_to_active_transition_passes(self):
        self.write("DRAFT")
        h = self.current_hash()
        self.write("ACTIVE", review(h))
        self.assertEqual(self.current_hash(), h)
        self.assertEqual(check_ready.check_repo(self.root), [])

    def test_ledger_active_without_gated_mission_fails(self):
        self.write("DRAFT")
        (self.root / "PROBLEMS.md").write_text(
            "# Problem ledger\n\n"
            "| Id | Problem | Area | Math status | Our state | Notes |\n"
            "|---|---|---|---|---|---|\n"
            "| [p](problems/p/) | Example | math | open | ACTIVE | one mission |\n"
        )
        errs = check_ready.check_repo(self.root)
        self.assertTrue(any("PROBLEMS.md" in e and "Our state = ACTIVE" in e for e in errs))

    def test_missing_status_fails(self):
        self.mission.write_text("# Mission\n\nWritten: 2026-12-05 by the main agent\n")
        self.assertEqual(len(check_ready.check_repo(self.root)), 1)


if __name__ == "__main__":
    unittest.main()
