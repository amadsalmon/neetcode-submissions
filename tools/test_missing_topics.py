import unittest

import missing_topics
from build_readme import TOPIC_ORDER


class IssueBodyTest(unittest.TestCase):
    def test_is_empty_when_every_problem_has_a_topic(self):
        self.assertEqual(missing_topics.issue_body([]), "")

    def test_lists_each_problem_and_an_example_entry(self):
        body = missing_topics.issue_body(["reorder-linked-list", "brand-new-problem"])
        self.assertIn("- reorder-linked-list\n- brand-new-problem\n", body)
        self.assertIn('`"reorder-linked-list": {"topic": "<topic>", "difficulty": "<difficulty>"}`', body)

    def test_names_the_topics_to_choose_from_without_guessing_one(self):
        body = missing_topics.issue_body(["brand-new-problem"])
        for topic in TOPIC_ORDER:
            self.assertIn(topic, body)
        self.assertIn("Difficulties: Easy, Medium, Hard.", body)

    def test_says_it_closes_itself(self):
        self.assertIn("closes itself", missing_topics.issue_body(["brand-new-problem"]))


if __name__ == "__main__":
    unittest.main()
