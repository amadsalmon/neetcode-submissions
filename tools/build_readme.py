"""Generate README.md from the submissions that NeetCode syncs into this repository."""

from __future__ import annotations

import json
import sys
from collections import Counter
from dataclasses import dataclass
from collections.abc import Mapping
from datetime import date
from pathlib import Path
from urllib.parse import quote

import charts
from history import first_submission_dates
from layout import ALGORITHMS_SECTION, SECTIONS, SUBMISSION_PATTERN

TOOLS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TOOLS_DIR.parent
METADATA_PATH = TOOLS_DIR / "problems.json"
README_PATH = REPO_ROOT / "README.md"
ASSETS_DIR = REPO_ROOT / "assets"
WEEKLY_CHART_FILE = "solved-per-week.svg"
TOPIC_CHART_FILE = "topic-share.svg"
WEEKS_SHOWN = 12

DIFFICULTIES = ("Easy", "Medium", "Hard")
UNCATEGORIZED = "Uncategorized"
TOPIC_ORDER = (
    "Arrays & Hashing",
    "Two Pointers",
    "Stack",
    "Binary Search",
    "Sliding Window",
    "Linked List",
    "Trees",
    "Heap / Priority Queue",
    "Backtracking",
    "Tries",
    "Graphs",
    "Advanced Graphs",
    "Dynamic Programming",
    "Greedy",
    "Intervals",
    "Math & Geometry",
    "Bit Manipulation",
)
MOST_ATTEMPTS_LIMIT = 5


@dataclass(frozen=True)
class Problem:
    section: str
    slug: str
    topic: str
    difficulty: str | None
    submissions: tuple[Path, ...]  # relative to the repository root, oldest first

    @property
    def key(self) -> str:
        return f"{self.section}/{self.slug}"

    @property
    def latest(self) -> Path:
        return self.submissions[-1]

    @property
    def latest_number(self) -> int:
        return submission_number(self.latest)

    @property
    def folder(self) -> Path:
        return self.latest.parent


def submission_number(path: Path) -> int:
    match = SUBMISSION_PATTERN.match(path.name)
    if match is None:
        raise ValueError(f"{path} is not a numbered submission")
    return int(match.group(1))


def load_metadata(path: Path) -> dict[str, dict[str, str]]:
    metadata = json.loads(path.read_text(encoding="utf-8"))
    for slug, entry in metadata.items():
        if entry["difficulty"] not in DIFFICULTIES:
            raise ValueError(f"{slug}: unknown difficulty {entry['difficulty']!r}")
    return metadata


def discover_problems(root: Path, metadata: dict[str, dict[str, str]]) -> list[Problem]:
    problems = []
    for section in SECTIONS:
        section_dir = root / section
        if not section_dir.is_dir():
            continue
        for folder in sorted(section_dir.iterdir()):
            submissions = _numbered_submissions(folder)
            if not submissions:
                continue
            topic, difficulty = _classify(section, folder.name, metadata)
            problems.append(
                Problem(
                    section=section,
                    slug=folder.name,
                    topic=topic,
                    difficulty=difficulty,
                    submissions=tuple(path.relative_to(root) for path in submissions),
                )
            )
    return problems


def _numbered_submissions(folder: Path) -> list[Path]:
    if not folder.is_dir():
        return []
    submissions = [path for path in folder.iterdir() if SUBMISSION_PATTERN.match(path.name)]
    return sorted(submissions, key=submission_number)


def _classify(section: str, slug: str, metadata: dict[str, dict[str, str]]) -> tuple[str, str | None]:
    if section != ALGORITHMS_SECTION:
        return section, None
    entry = metadata.get(slug)
    if entry is None:
        return UNCATEGORIZED, None
    return entry["topic"], entry["difficulty"]


def render_readme(problems: list[Problem], first_submission_days: Mapping[str, date]) -> str:
    parts = [
        _render_header(),
        _render_at_a_glance(problems, first_submission_days),
        _render_activity(),
        _render_layout(),
        _render_automation(),
        _render_highlights(problems),
        _render_problems(problems),
        _render_footer(),
    ]
    return "\n\n".join(parts) + "\n"


def _render_header() -> str:
    return "\n".join(
        [
            "# NeetCode Submissions",
            "",
            "> **This repository maintains itself, and I designed and built how.** "
            "[NeetCode](https://neetcode.io)'s GitHub Sync only pushes my raw submissions here. "
            "Everything else on this page is my own work: sorting the problems by topic and difficulty, "
            "the [generator](tools/build_readme.py) that builds this README and its charts from the "
            "repository and its git history, its tests, and the "
            "[GitHub Action](.github/workflows/readme.yml) that reruns it on every sync. "
            "Please don't edit the README by hand: changes are overwritten.",
            "",
            "Every submission is kept as it was submitted, retries included. Nothing is curated, "
            "so what you see is the actual working process.",
        ]
    )


def _render_at_a_glance(problems: list[Problem], first_submission_days: Mapping[str, date]) -> str:
    active_days = {first_submission_days[p.key] for p in problems if p.key in first_submission_days}
    lines = [
        "## At a glance",
        "",
        f"- **{len(problems)} problems** across **{len(active_days)} active days**",
    ]
    for section in SECTIONS:
        count = sum(1 for problem in problems if problem.section == section)
        if count:
            lines.append(f"- {section}: {count}")
    lines.append(f"- Difficulty of the algorithm problems: {_difficulty_summary(problems)}")
    return "\n".join(lines)


def _difficulty_summary(problems: list[Problem]) -> str:
    algorithms = [problem for problem in problems if problem.section == ALGORITHMS_SECTION]
    counts = [(name, sum(1 for p in algorithms if p.difficulty == name)) for name in DIFFICULTIES]
    summary = ", ".join(f"{count} {name}" for name, count in counts)
    unclassified = sum(1 for problem in algorithms if problem.difficulty is None)
    return f"{summary}, {unclassified} not yet classified" if unclassified else summary


def _render_activity() -> str:
    return "\n".join(
        [
            "## Activity",
            "",
            f"![Problems solved per week](assets/{WEEKLY_CHART_FILE})",
            "",
            f"![Share of problems by topic](assets/{TOPIC_CHART_FILE})",
        ]
    )


def render_charts(problems: list[Problem], first_submission_days: Mapping[str, date], today: date) -> dict[str, str]:
    """Return the SVG chart files, keyed by file name."""
    solved_days = [first_submission_days[p.key] for p in problems if p.key in first_submission_days]
    algorithms = [p for p in problems if p.section == ALGORITHMS_SECTION]
    topic_counts = Counter(p.topic for p in algorithms if p.topic != UNCATEGORIZED)
    return {
        WEEKLY_CHART_FILE: charts.weekly_chart(charts.solved_per_week(solved_days, today, WEEKS_SHOWN)),
        TOPIC_CHART_FILE: charts.topic_chart(topic_counts, sum(1 for p in algorithms if p.topic == UNCATEGORIZED)),
    }


def _render_layout() -> str:
    return "\n".join(
        [
            "## How it's organized",
            "",
            "```",
            "Data Structures & Algorithms/<problem>/submission-N.py",
            "Design Patterns/<pattern>/submission-N.py",
            "SQL/<problem>/submission-N.sql",
            "```",
            "",
            "The number in a file name is NeetCode's own submission counter for that problem. "
            "Only the submissions that NeetCode syncs are saved here, so the numbers can have gaps.",
        ]
    )


def _render_automation() -> str:
    return "\n".join(
        [
            "## How this repository maintains itself",
            "",
            "I built the pipeline below so that submitting a solution is the only step. "
            "The Action also runs every Monday, so the rolling charts stay current in quiet weeks.",
            "",
            "```mermaid",
            "flowchart LR",
            "    subgraph NeetCode",
            "        A[I submit a solution] --> B[GitHub Sync pushes it here]",
            "    end",
            "    subgraph Automation I built",
            "        C[GitHub Action starts] --> D[Generator reads the folders and git history]",
            "        D --> E[Sorts problems by topic and difficulty]",
            "        E --> F[Rebuilds the README and charts]",
            "        F --> G[Commits only README.md and assets]",
            "    end",
            "    B --> C",
            "```",
        ]
    )


def _render_highlights(problems: list[Problem]) -> str:
    hard = _sorted_by_name([p for p in problems if p.difficulty == "Hard"])
    persistent = sorted(
        (p for p in problems if p.latest_number > 0),
        key=lambda p: (-p.latest_number, p.slug),
    )[:MOST_ATTEMPTS_LIMIT]
    lines = ["## Highlights", ""]
    if hard:
        lines += ["**Hard problems**", ""]
        lines += [f"- {_problem_link(p)}: up to {p.latest.stem}" for p in hard]
        lines.append("")
    if persistent:
        lines += ["**Longest runs**", ""]
        lines += [f"- {_problem_link(p)}: up to {p.latest.stem}" for p in persistent]
    return "\n".join(lines).rstrip()


def _render_problems(problems: list[Problem]) -> str:
    lines = ["## Problems"]
    for topic in _topics_in_order(problems):
        in_topic = [p for p in problems if p.topic == topic]
        lines += ["", f"### {topic} ({len(in_topic)})", ""]
        lines += ["| Problem | Difficulty | Latest |", "| --- | --- | --- |"]
        for problem in sorted(in_topic, key=_difficulty_then_slug):
            lines.append(
                f"| {_problem_link(problem)} | {problem.difficulty or '-'} "
                f"| {_link(problem.latest.stem, problem.latest)} |"
            )
    return "\n".join(lines)


def _render_footer() -> str:
    return (
        "---\n\n"
        "<sub>Synced automatically from [NeetCode.io](https://neetcode.io) via GitHub Sync. "
        "This README is generated automatically.</sub>"
    )


def _topics_in_order(problems: list[Problem]) -> list[str]:
    present = {problem.topic for problem in problems}
    known = [topic for topic in TOPIC_ORDER if topic in present]
    sections = [section for section in SECTIONS[1:] if section in present]
    other = sorted(present - set(known) - set(sections) - {UNCATEGORIZED})
    uncategorized = [UNCATEGORIZED] if UNCATEGORIZED in present else []
    return known + other + sections + uncategorized


def _difficulty_then_slug(problem: Problem) -> tuple[int, str]:
    rank = DIFFICULTIES.index(problem.difficulty) if problem.difficulty else len(DIFFICULTIES)
    return rank, problem.slug


def _sorted_by_name(problems: list[Problem]) -> list[Problem]:
    return sorted(problems, key=lambda problem: problem.slug)


def _problem_link(problem: Problem) -> str:
    return _link(problem.slug, problem.folder)


def _link(label: str, path: Path) -> str:
    return f"[{label}]({quote(path.as_posix())})"


def main() -> None:
    metadata = load_metadata(METADATA_PATH)
    problems = discover_problems(REPO_ROOT, metadata)
    for problem in problems:
        if problem.topic == UNCATEGORIZED:
            print(f"No entry in tools/problems.json for '{problem.slug}'", file=sys.stderr)
    first_submission_days = first_submission_dates(REPO_ROOT)
    README_PATH.write_text(render_readme(problems, first_submission_days), encoding="utf-8")
    ASSETS_DIR.mkdir(exist_ok=True)
    for file_name, svg in render_charts(problems, first_submission_days, date.today()).items():
        (ASSETS_DIR / file_name).write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
