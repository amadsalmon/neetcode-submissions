import os
import subprocess
import tempfile
import unittest
from datetime import date
from pathlib import Path

from history import first_submission_dates


class FirstSubmissionDatesTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.git("init", "-q")

    def git(self, *args, day=None):
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
        if day:
            env["GIT_AUTHOR_DATE"] = env["GIT_COMMITTER_DATE"] = f"{day}T12:00:00+00:00"
        subprocess.run(["git", "-C", str(self.root), *args], check=True, env=env, capture_output=True)

    def commit(self, day, *files):
        for name in files:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"{day} {name}", encoding="utf-8")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "commit", day=day)

    def test_uses_the_earliest_commit_of_each_problem(self):
        self.commit("2026-11-02", "Data Structures & Algorithms/two-integer-sum/submission-0.py")
        self.commit("2026-11-05", "Data Structures & Algorithms/two-integer-sum/submission-1.py")
        self.commit("2026-11-06", "SQL/some-query/submission-0.sql")
        self.assertEqual(
            first_submission_dates(self.root),
            {
                "Data Structures & Algorithms/two-integer-sum": date(2026, 11, 2),
                "SQL/some-query": date(2026, 11, 6),
            },
        )

    def test_ignores_files_that_are_not_submissions(self):
        self.commit(
            "2026-11-02",
            "README.md",
            "tools/build_readme.py",
            "Data Structures & Algorithms/two-integer-sum/notes.txt",
            "Elsewhere/two-integer-sum/submission-0.py",
        )
        self.assertEqual(first_submission_dates(self.root), {})


if __name__ == "__main__":
    unittest.main()
