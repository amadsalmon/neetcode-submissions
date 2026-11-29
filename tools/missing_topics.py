"""Print the text of the GitHub issue about problems that have no topic yet.

Prints nothing when every problem has one.
"""

from __future__ import annotations

from build_readme import (
    DIFFICULTIES,
    METADATA_PATH,
    REPO_ROOT,
    TOPIC_ORDER,
    UNCATEGORIZED,
    discover_problems,
    load_metadata,
)


def issue_body(slugs: list[str]) -> str:
    if not slugs:
        return ""
    problems = "\n".join(f"- {slug}" for slug in slugs)
    example = f'"{slugs[0]}": {{"topic": "<topic>", "difficulty": "<difficulty>"}}'
    return (
        "These problems were synced but have no entry in `tools/problems.json`, "
        "so the README lists them as Uncategorized:\n\n"
        f"{problems}\n\n"
        f"Add one line per problem, for example:\n\n`{example}`\n\n"
        f"Topics: {', '.join(TOPIC_ORDER)}.\n\n"
        f"Difficulties: {', '.join(DIFFICULTIES)}.\n\n"
        "This issue closes itself once every problem has an entry.\n"
    )


def main() -> None:
    problems = discover_problems(REPO_ROOT, load_metadata(METADATA_PATH))
    slugs = sorted(problem.slug for problem in problems if problem.topic == UNCATEGORIZED)
    print(issue_body(slugs), end="")


if __name__ == "__main__":
    main()
