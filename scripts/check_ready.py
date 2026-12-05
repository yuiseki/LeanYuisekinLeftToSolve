#!/usr/bin/env python3
"""Process check for mission status and ledger consistency.

This script makes NO mathematical judgment. It only prevents skipping or
bypassing the documented review process.

Rules enforced:
1. Every mission at `problems/<id>/missions/*.md` must have exactly one
   header `Status:` line (before the first `## ` heading) starting with a
   known status token.
2. A mission whose `Status:` starts with `READY` or `ACTIVE` must have a
   review record at `problems/<id>/reviews/<mission-filename>` that:
   - has exactly one header `Verdict: APPROVE`,
   - has exactly one header `Reviewer:` distinct from the mission's `Written:`
     author (and not an unfilled template placeholder),
   - has exactly one header `Date:` in `YYYY-MM-DD` format,
   - has `Mission: missions/<mission-filename>` (when present),
   - records `Mission hash:` equal to the mission's current canonical hash
     (SHA-256 of the mission with only its single header `Status:` line
     removed, plus the problem brief `../README.md` and any linked problem
     documents such as `../approaches.md`—excluding `status.md`—so edits to
     underlying mathematical statements also invalidate approvals),
   - includes non-empty, non-placeholder `## Scope of the review` and
     `## Findings` sections, and has no unresolved bullet/numbered items in
     `## Required changes`.
3. Every review file at `problems/<id>/reviews/*.md` must correspond to an
   existing mission (no orphan reviews) and satisfy basic header hygiene
   (`Reviewer` distinct from author, valid `Verdict`, valid `Date`), while
   allowing `REVISE`/`REJECT` or stale hashes on non-gated missions.
4. Ledger consistency: if `PROBLEMS.md` lists a problem's `Our state` as
   `READY` or `ACTIVE`, that problem must have at least one valid `READY` or
   `ACTIVE` mission passing the review gate.

Limitations (cannot be guaranteed mechanically):
- `Reviewer != Author` is a string comparison, not cryptographic identity.
- Mathematical soundness, reduction validity, completeness of enumerations,
  citation accuracy, and compute-budget realism are the reviewer's
  responsibility.

Usage:
  python3 scripts/check_ready.py hash <mission.md>
  python3 scripts/check_ready.py check [<repo-root>]
"""

import hashlib
import re
import sys
from pathlib import Path

STATUS_TOKEN_RE = re.compile(r"^([A-Za-z_]+)")
AUTHOR_RE = re.compile(r"^Written:.*\bby\s+(.+?)\s*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
PLACEHOLDER_RE = re.compile(r"<[^>\n]{2,}>")
LIST_ITEM_RE = re.compile(r"^\s*(?:[-*]|\d+\.)\s+\S")
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
LEDGER_ROW_RE = re.compile(r"^\|\s*\[([^\]]+)\]\(problems/([^/\)]+)/?\)\s*\|")

VALID_MISSION_STATUSES = {
    "DRAFT",
    "IN_REVIEW",
    "READY",
    "ACTIVE",
    "BLOCKED",
    "PARKED",
    "DONE",
    "REJECTED",
    "SUPERSEDED",
}
GATED_MISSION_STATUSES = {"READY", "ACTIVE"}
VALID_VERDICTS = {"APPROVE", "REVISE", "REJECT"}


def split_header_and_body(text: str) -> tuple[list[str], list[str]]:
    """Split lines into header (before first `## ` heading) and body."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("## "):
            return lines[:i], lines[i:]
    return lines, []


def header_fields(header_lines: list[str], name: str) -> list[str]:
    """Return all values for `^<name>: <value>` in header lines."""
    pat = re.compile(rf"^{re.escape(name)}:\s*(.*?)\s*$")
    values = []
    for line in header_lines:
        m = pat.match(line)
        if m:
            values.append(m.group(1))
    return values


def parse_sections(text: str) -> dict[str, str]:
    """Extract level-2 Markdown sections (`## Heading`) keyed by lowercased title."""
    sections: dict[str, str] = {}
    current = None
    buf: list[str] = []
    for line in text.splitlines():
        if line.startswith("## "):
            if current is not None:
                sections[current] = "\n".join(buf).strip()
            current = line[3:].strip().lower()
            buf = []
        elif current is not None:
            buf.append(line)
    if current is not None:
        sections[current] = "\n".join(buf).strip()
    return sections


def extract_author(header_lines: list[str]) -> str | None:
    for line in header_lines:
        m = AUTHOR_RE.match(line)
        if m:
            return m.group(1).strip()
    return None


def _strip_single_header_status(text: str) -> str:
    """Remove only the first header `Status:` line (before the first `## `)."""
    lines = text.splitlines()
    kept: list[str] = []
    removed = False
    in_header = True
    for line in lines:
        if in_header and line.startswith("## "):
            in_header = False
        if in_header and not removed and line.startswith("Status:"):
            removed = True
            continue
        kept.append(line)
    return "\n".join(kept)


def mission_dependencies(path: Path) -> list[Path]:
    """Return sorted problem-local documents that a mission depends on.

    Includes `problems/<id>/README.md` (if present) and any Markdown links
    pointing to files within `problems/<id>/`, excluding `status.md`,
    `reviews/*`, and the mission file itself.
    """
    mission_resolved = path.resolve()
    problem_dir = mission_resolved.parent.parent
    deps: set[Path] = set()

    readme = problem_dir / "README.md"
    if readme.is_file() and readme.resolve() != mission_resolved:
        deps.add(readme.resolve())

    text = path.read_text(encoding="utf-8")
    for target in MD_LINK_RE.findall(text):
        if "://" in target or target.startswith("#"):
            continue
        rel_target = target.split("#", 1)[0].strip()
        if not rel_target:
            continue
        candidate = (mission_resolved.parent / rel_target).resolve()
        if not candidate.is_file() or candidate == mission_resolved:
            continue
        try:
            rel_to_problem = candidate.relative_to(problem_dir)
        except ValueError:
            continue
        if rel_to_problem.name.lower() == "status.md":
            continue
        if rel_to_problem.parts and rel_to_problem.parts[0] == "reviews":
            continue
        deps.add(candidate)

    return sorted(deps, key=lambda p: p.relative_to(problem_dir).as_posix())


def mission_hash(text: str) -> str:
    """SHA-256 of standalone mission text with only its header `Status:` removed."""
    return hashlib.sha256(_strip_single_header_status(text).encode("utf-8")).hexdigest()


def mission_hash_for_path(path: Path) -> str:
    """SHA-256 of a mission plus its dependent problem documents (e.g. README/approaches).

    Changing `Status:` (e.g. DRAFT -> READY -> ACTIVE) keeps the hash; editing
    any other mission line or any dependent mathematical document invalidates it.
    """
    text = path.read_text(encoding="utf-8")
    chunks = [_strip_single_header_status(text)]
    problem_dir = path.resolve().parent.parent
    for dep in mission_dependencies(path):
        rel = dep.relative_to(problem_dir).as_posix()
        dep_text = "\n".join(dep.read_text(encoding="utf-8").splitlines())
        chunks.append(f"\n--- DEP: {rel} ---\n{dep_text}")
    return hashlib.sha256("".join(chunks).encode("utf-8")).hexdigest()


def _is_placeholder(value: str) -> bool:
    return bool(PLACEHOLDER_RE.search(value))


def _is_substantive_section(content: str) -> bool:
    """Return True if a review section has real content beyond template boilerplate."""
    if not content:
        return False
    lines = [ln.strip() for ln in content.splitlines() if ln.strip()]
    non_placeholder = [ln for ln in lines if not _is_placeholder(ln)]
    if not non_placeholder:
        return False
    joined = " ".join(non_placeholder).lower()
    if joined in {"pass", "ok", "lgtm", "tbd", "todo", "none", "n/a"}:
        return False
    return True


def _has_open_required_changes(content: str) -> bool:
    """Return True if `## Required changes` contains concrete unresolved items."""
    if not content:
        return False
    for line in content.splitlines():
        stripped = line.strip()
        if not stripped or _is_placeholder(stripped):
            continue
        if LIST_ITEM_RE.match(line):
            return True
    return False


def check_review_header(
    review: Path,
    mission: Path,
    author: str | None,
    require_approve: bool,
    expected_hash: str | None = None,
) -> list[str]:
    rtext = review.read_text(encoding="utf-8")
    rheader, _ = split_header_and_body(rtext)
    errors: list[str] = []

    verdicts = header_fields(rheader, "Verdict")
    if len(verdicts) == 0:
        errors.append(f"{review}: missing Verdict header")
        verdict = ""
    elif len(verdicts) > 1:
        errors.append(f"{review}: duplicate Verdict headers")
        verdict = verdicts[0].upper()
    else:
        verdict = verdicts[0].strip().upper()
        if verdict not in VALID_VERDICTS:
            errors.append(
                f"{review}: invalid Verdict {verdicts[0]!r} "
                f"(expected one of {sorted(VALID_VERDICTS)})"
            )
    if require_approve and verdict != "APPROVE":
        errors.append(f"{review}: Verdict is not APPROVE")

    reviewers = header_fields(rheader, "Reviewer")
    if len(reviewers) == 0 or not reviewers[0].strip():
        errors.append(f"{review}: no Reviewer")
    elif len(reviewers) > 1:
        errors.append(f"{review}: duplicate Reviewer headers")
    else:
        reviewer = reviewers[0].strip()
        if _is_placeholder(reviewer):
            errors.append(f"{review}: Reviewer contains unfilled template placeholder")
        elif author is None:
            errors.append(f"{mission}: no author on the Written line")
        elif reviewer.lower() == author.strip().lower():
            errors.append(f"{review}: Reviewer is the mission's author")

    dates = header_fields(rheader, "Date")
    if len(dates) == 0:
        errors.append(f"{review}: missing Date header")
    elif len(dates) > 1:
        errors.append(f"{review}: duplicate Date headers")
    elif not DATE_RE.match(dates[0].strip()):
        errors.append(f"{review}: Date {dates[0]!r} must be YYYY-MM-DD")

    missions = header_fields(rheader, "Mission")
    expected_rel = f"missions/{mission.name}"
    if len(missions) > 1:
        errors.append(f"{review}: duplicate Mission headers")
    elif len(missions) == 1 and missions[0].strip() != expected_rel:
        errors.append(
            f"{review}: Mission header {missions[0]!r} does not match {expected_rel!r}"
        )

    hashes = header_fields(rheader, "Mission hash")
    if len(hashes) == 0:
        errors.append(f"{review}: missing Mission hash header")
    elif len(hashes) > 1:
        errors.append(f"{review}: duplicate Mission hash headers")
    else:
        rhash = hashes[0].strip().lower()
        if not SHA256_RE.match(rhash):
            errors.append(f"{review}: Mission hash is not a 64-hex SHA-256 digest")
        elif require_approve and expected_hash is not None and rhash != expected_hash:
            errors.append(
                f"{review}: Mission hash does not match the current mission "
                f"(or its dependent problem documents)"
            )

    if require_approve:
        sections = parse_sections(rtext)
        scope = sections.get("scope of the review", "")
        if not _is_substantive_section(scope):
            errors.append(
                f"{review}: missing or non-substantive '## Scope of the review' section"
            )
        findings = sections.get("findings", "")
        if not _is_substantive_section(findings):
            errors.append(
                f"{review}: missing or non-substantive '## Findings' section"
            )
        for sec_name, sec_body in sections.items():
            if sec_name.startswith("required changes") and _has_open_required_changes(sec_body):
                errors.append(
                    f"{review}: Verdict is APPROVE but '## {sec_name}' still lists open items"
                )

    return errors


def check_mission(path: Path) -> tuple[bool, list[str]]:
    """Check one mission file. Returns (is_valid_gated, errors)."""
    text = path.read_text(encoding="utf-8")
    header, _ = split_header_and_body(text)
    statuses = header_fields(header, "Status")
    if len(statuses) == 0:
        return False, [f"{path}: no Status line in header"]
    if len(statuses) > 1:
        return False, [f"{path}: duplicate Status lines in header"]

    token_m = STATUS_TOKEN_RE.match(statuses[0])
    if not token_m:
        return False, [f"{path}: empty or malformed Status line"]
    status_token = token_m.group(1).upper()
    if status_token not in VALID_MISSION_STATUSES:
        return False, [
            f"{path}: unknown Status token {status_token!r} "
            f"(expected one of {sorted(VALID_MISSION_STATUSES)})"
        ]

    author = extract_author(header)
    review = path.parent.parent / "reviews" / path.name

    if status_token in GATED_MISSION_STATUSES:
        if not review.exists():
            return False, [
                f"{path}: {status_token} without a review record at {review}"
            ]
        errors = check_review_header(
            review=review,
            mission=path,
            author=author,
            require_approve=True,
            expected_hash=mission_hash_for_path(path),
        )
        return (len(errors) == 0), errors

    if review.exists():
        errors = check_review_header(
            review=review,
            mission=path,
            author=author,
            require_approve=False,
            expected_hash=None,
        )
        return False, errors

    return False, []


def check_ledger_consistency(root: Path, gated_counts: dict[str, int]) -> list[str]:
    """Verify PROBLEMS.md does not mark a problem READY/ACTIVE without a gated mission."""
    ledger = root / "PROBLEMS.md"
    if not ledger.exists():
        return []
    errors: list[str] = []
    for lineno, line in enumerate(ledger.read_text(encoding="utf-8").splitlines(), start=1):
        m = LEDGER_ROW_RE.match(line)
        if not m:
            continue
        problem_id = m.group(2)
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5:
            continue
        our_state = cells[4].upper()
        if our_state in GATED_MISSION_STATUSES and gated_counts.get(problem_id, 0) == 0:
            errors.append(
                f"{ledger}:{lineno}: problem {problem_id!r} has Our state = {our_state} "
                f"in PROBLEMS.md, but has no valid READY/ACTIVE mission"
            )
    return errors


def check_repo(root: Path) -> list[str]:
    errors: list[str] = []
    gated_counts: dict[str, int] = {}

    for path in sorted(root.glob("problems/*/missions/*.md")):
        problem_id = path.parent.parent.name
        is_gated, merrs = check_mission(path)
        errors.extend(merrs)
        if is_gated:
            gated_counts[problem_id] = gated_counts.get(problem_id, 0) + 1

    for review in sorted(root.glob("problems/*/reviews/*.md")):
        mission = review.parent.parent / "missions" / review.name
        if not mission.exists():
            errors.append(
                f"{review}: orphan review record (no matching mission at {mission})"
            )

    errors.extend(check_ledger_consistency(root, gated_counts))
    return errors


def main(argv: list[str]) -> int:
    if len(argv) >= 2 and argv[0] == "hash":
        print(mission_hash_for_path(Path(argv[1])))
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
