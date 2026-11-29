import tempfile
import unittest
from datetime import date
from pathlib import Path

import build_readme
from build_readme import UNCATEGORIZED, Problem
from layout import ALGORITHMS_SECTION

METADATA = {
    "two-integer-sum": {"topic": "Arrays & Hashing", "difficulty": "Easy"},
    "trapping-rain-water": {"topic": "Two Pointers", "difficulty": "Hard"},
    "valid-sudoku": {"topic": "Arrays & Hashing", "difficulty": "Medium"},
}


def make_tree(root: Path, files: list[str]) -> None:
    for name in files:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("", encoding="utf-8")


class DiscoverProblemsTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def discover(self, files):
        make_tree(self.root, files)
        return build_readme.discover_problems(self.root, METADATA)

    def test_orders_submissions_numerically(self):
        problems = self.discover(
            [f"{ALGORITHMS_SECTION}/two-integer-sum/submission-{n}.py" for n in (0, 2, 10)]
        )
        self.assertEqual(
            [path.name for path in problems[0].submissions],
            ["submission-0.py", "submission-2.py", "submission-10.py"],
        )
        self.assertEqual(problems[0].latest.name, "submission-10.py")

    def test_ignores_files_that_are_not_submissions(self):
        problems = self.discover(
            [
                f"{ALGORITHMS_SECTION}/two-integer-sum/submission-0.py",
                f"{ALGORITHMS_SECTION}/two-integer-sum/notes.txt",
                f"{ALGORITHMS_SECTION}/empty-folder/notes.txt",
                f"{ALGORITHMS_SECTION}/stray-file.py",
            ]
        )
        self.assertEqual([problem.slug for problem in problems], ["two-integer-sum"])
        self.assertEqual(len(problems[0].submissions), 1)

    def test_classifies_algorithms_from_metadata_and_other_sections_by_folder(self):
        problems = self.discover(
            [
                f"{ALGORITHMS_SECTION}/trapping-rain-water/submission-0.py",
                "SQL/some-query/submission-0.sql",
                "Design Patterns/adapter/submission-0.py",
            ]
        )
        by_slug = {problem.slug: problem for problem in problems}
        self.assertEqual(by_slug["trapping-rain-water"].topic, "Two Pointers")
        self.assertEqual(by_slug["trapping-rain-water"].difficulty, "Hard")
        self.assertEqual(by_slug["some-query"].topic, "SQL")
        self.assertEqual(by_slug["adapter"].topic, "Design Patterns")
        self.assertIsNone(by_slug["adapter"].difficulty)

    def test_problem_missing_from_metadata_is_uncategorized(self):
        problems = self.discover([f"{ALGORITHMS_SECTION}/brand-new-problem/submission-0.py"])
        self.assertEqual(problems[0].topic, UNCATEGORIZED)
        self.assertIsNone(problems[0].difficulty)


class LoadMetadataTest(unittest.TestCase):
    def test_rejects_unknown_difficulty(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "problems.json"
            path.write_text('{"x": {"topic": "Stack", "difficulty": "Extreme"}}', encoding="utf-8")
            with self.assertRaises(ValueError):
                build_readme.load_metadata(path)

    def test_repository_metadata_is_valid(self):
        metadata = build_readme.load_metadata(build_readme.METADATA_PATH)
        topics = {entry["topic"] for entry in metadata.values()}
        self.assertLessEqual(topics, set(build_readme.TOPIC_ORDER))


def problem(slug, topic, difficulty, numbers, section=ALGORITHMS_SECTION):
    folder = Path(section) / slug
    return Problem(
        section=section,
        slug=slug,
        topic=topic,
        difficulty=difficulty,
        submissions=tuple(folder / f"submission-{n}.py" for n in numbers),
    )


class RenderReadmeTest(unittest.TestCase):
    def setUp(self):
        self.problems = [
            problem("valid-sudoku", "Arrays & Hashing", "Medium", (0, 2, 5)),
            problem("two-integer-sum", "Arrays & Hashing", "Easy", (0,)),
            problem("trapping-rain-water", "Two Pointers", "Hard", (1, 3)),
            problem("adapter", "Design Patterns", None, (0,), section="Design Patterns"),
            problem("brand-new-problem", UNCATEGORIZED, None, (0,)),
        ]
        self.readme = build_readme.render_readme(self.problems)

    def test_credits_the_automation_to_its_author(self):
        self.assertIn("A [script](tools/build_readme.py) I set up maintains this repository automatically", self.readme)
        self.assertIn("NeetCode's GitHub Sync only pushes my submissions here", self.readme)
        self.assertIn("(.github/workflows/readme.yml)", self.readme)

    def test_pipeline_text_links_to_the_automation(self):
        pipeline = self.readme.split("## How this repository maintains itself")[1].split("\n## ")[0]
        self.assertIn('Each time I solve a problem and click "Submit", [NeetCode](https://neetcode.io) syncs', pipeline)
        self.assertIn("[GitHub Action](.github/workflows/readme.yml)", pipeline)
        self.assertIn("[script](tools/build_readme.py)", pipeline)
        self.assertIn("[tools](tools)", pipeline)

    def test_explains_the_pipeline_with_a_diagram(self):
        self.assertIn("## How this repository maintains itself", self.readme)
        self.assertIn("![How this repository maintains itself](assets/pipeline.svg)", self.readme)
        self.assertNotIn("mermaid", self.readme)

    def test_at_a_glance_holds_the_stats_and_both_charts(self):
        at_a_glance = self.readme.split("## At a glance")[1].split("\n## ")[0]
        self.assertIn("- **5 problems**\n", at_a_glance)
        self.assertNotIn("active days", self.readme)
        self.assertIn("![Problems solved per week](assets/solved-per-week.svg)", at_a_glance)
        self.assertIn("![Share of problems by topic](assets/topic-share.svg)", at_a_glance)
        self.assertNotIn("## Activity", self.readme)

    def test_tables_do_not_count_saved_submissions(self):
        self.assertIn("| Problem | Difficulty | Latest |", self.readme)
        self.assertNotIn("Saved", self.readme)

    def test_sections_follow_topic_order_with_uncategorized_last(self):
        positions = [
            self.readme.index(f"### {heading}")
            for heading in (
                "Arrays & Hashing (2)",
                "Two Pointers (1)",
                "Design Patterns (1)",
                f"{UNCATEGORIZED} (1)",
            )
        ]
        self.assertEqual(positions, sorted(positions))

    def test_rows_are_sorted_by_difficulty_and_link_to_the_latest_submission(self):
        self.assertLess(self.readme.index("| [two-integer-sum]"), self.readme.index("| [valid-sudoku]"))
        self.assertIn(
            "[submission-5](Data%20Structures%20%26%20Algorithms/valid-sudoku/submission-5.py)",
            self.readme,
        )

    def test_highlights_list_hard_problems_and_longest_runs(self):
        self.assertIn("**Hard problems**\n\n- [trapping-rain-water](", self.readme)
        self.assertIn("): up to submission-3", self.readme)
        self.assertIn("**Longest runs**\n\n- [valid-sudoku](", self.readme)

    def test_output_is_deterministic(self):
        reordered = build_readme.render_readme(list(reversed(self.problems)))
        self.assertEqual(self.readme, reordered)


class RenderAssetsTest(unittest.TestCase):
    def test_topic_chart_counts_only_categorized_algorithm_problems(self):
        problems = [
            problem("two-integer-sum", "Arrays & Hashing", "Easy", (0,)),
            problem("valid-sudoku", "Arrays & Hashing", "Medium", (0,)),
            problem("brand-new-problem", UNCATEGORIZED, None, (0,)),
            problem("adapter", "Design Patterns", None, (0,), section="Design Patterns"),
        ]
        files = build_readme.render_assets(problems, {}, date(2026, 11, 29))
        self.assertEqual(set(files), {"solved-per-week.svg", "topic-share.svg", "pipeline.svg"})
        topic_chart = files["topic-share.svg"]
        self.assertIn("2 data structures and algorithms problems (1 not yet categorized)", topic_chart)
        self.assertNotIn("Design Patterns", topic_chart)


if __name__ == "__main__":
    unittest.main()
