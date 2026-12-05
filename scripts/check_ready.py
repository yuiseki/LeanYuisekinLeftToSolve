#!/usr/bin/env python3
"""Process check for mission status. It makes no mathematical judgment.

Rule: a mission whose "Status:" line starts with READY must have a review
record at problems/<id>/reviews/<mission-stem>.md that
  - has "Verdict: APPROVE",
  - names a "Reviewer:" different from the mission's author,
  - records "Mission hash:" equal to the mission's current hash.

The mission hash is the SHA-256 of the mission file with its "Status:" line
removed, so changing DRAFT to READY keeps the hash, and any other edit
invalidates the review.

Usage:
  python3 scripts/check_ready.py hash <mission.md>
  python3 scripts/check_ready.py check [<repo-root>]
"""

import hashlib
import re
import sys
from pathlib import Path

STATUS_RE = re.compile(r"^Status:\s*(\S+)", re.MULTILINE)
AUTHOR_RE = re.compile(r"^Written:.*\bby\s+(.+?)\s*$", re.MULTILINE)


def field(text: str, name: str):
    m = re.search(rf"^{re.escape(name)}:\s*(.+?)\s*$", text, re.MULTILINE)
    return m.group(1) if m else None


def mission_hash(text: str) -> str:
    kept = [line for line in text.splitlines() if not line.startswith("Status:")]
    return hashlib.sha256("\n".join(kept).encode("utf-8")).hexdigest()


def check_mission(path: Path) -> list:
    text = path.read_text(encoding="utf-8")
    status = STATUS_RE.search(text)
    if status is None:
        return [f"{path}: no Status line"]
    if not status.group(1).upper().startswith("READY"):
        return []
    author_m = AUTHOR_RE.search(text)
    author = author_m.group(1) if author_m else None
    review = path.parent.parent / "reviews" / path.name
    if not review.exists():
        return [f"{path}: READY without a review record at {review}"]
    rtext = review.read_text(encoding="utf-8")
    errors = []
    if (field(rtext, "Verdict") or "").upper() != "APPROVE":
        errors.append(f"{review}: Verdict is not APPROVE")
    reviewer = field(rtext, "Reviewer")
    if not reviewer:
        errors.append(f"{review}: no Reviewer")
    elif author is None:
        errors.append(f"{path}: no author on the Written line")
    elif reviewer.strip().lower() == author.strip().lower():
        errors.append(f"{review}: Reviewer is the mission's author")
    if field(rtext, "Mission hash") != mission_hash(text):
        errors.append(f"{review}: Mission hash does not match the current mission")
    return errors


def check_repo(root: Path) -> list:
    errors = []
    for path in sorted(root.glob("problems/*/missions/*.md")):
        errors.extend(check_mission(path))
    return errors


def main(argv: list) -> int:
    if len(argv) >= 2 and argv[0] == "hash":
        print(mission_hash(Path(argv[1]).read_text(encoding="utf-8")))
        return 0
    if argv and argv[0] == "check":
        root = Path(argv[1]) if len(argv) > 1 else Path(".")
        errors = check_repo(root)
        for e in errors:
            print(e)
        n = len(list(root.glob("problems/*/missions/*.md")))
        print(f"{n} missions checked, {len(errors)} error(s)")
        return 1 if errors else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
