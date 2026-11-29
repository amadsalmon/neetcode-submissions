"""Read when each problem was first submitted from the repository's git history."""

from __future__ import annotations

import subprocess
from datetime import date
from pathlib import Path, PurePosixPath

from layout import SECTIONS, SUBMISSION_PATTERN

COMMIT_MARKER = "@@"


def first_submission_dates(repo_root: Path) -> dict[str, date]:
    """Map '<section>/<problem>' to the earliest commit date of any of its submissions."""
    log = subprocess.run(
        [
            "git", "-c", "core.quotePath=false", "-C", str(repo_root),
            "log", "--name-only", "--date=short", f"--format={COMMIT_MARKER}%ad",
        ],
        capture_output=True,
        text=True,
        check=True,
    ).stdout

    first_dates: dict[str, date] = {}
    commit_day = None
    for line in log.splitlines():
        if line.startswith(COMMIT_MARKER):
            commit_day = date.fromisoformat(line[len(COMMIT_MARKER):])
            continue
        parts = PurePosixPath(line).parts
        if len(parts) != 3 or parts[0] not in SECTIONS or not SUBMISSION_PATTERN.match(parts[2]):
            continue
        problem = f"{parts[0]}/{parts[1]}"
        first_dates[problem] = min(commit_day, first_dates.get(problem, commit_day))
    return first_dates
