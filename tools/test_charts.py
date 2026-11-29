import unittest
import xml.etree.ElementTree as ET
from datetime import date

import charts

SVG = "{http://www.w3.org/2000/svg}"


def parse(svg: str) -> ET.Element:
    return ET.fromstring(svg)


def texts(root: ET.Element) -> list[str]:
    return [element.text for element in root.iter(f"{SVG}text")]


class SolvedPerWeekTest(unittest.TestCase):
    def test_returns_the_requested_number_of_weeks_ending_with_the_current_one(self):
        buckets = charts.solved_per_week([], today=date(2026, 11, 29), weeks=12)
        self.assertEqual(len(buckets), 12)
        self.assertEqual(buckets[-1][0], date(2026, 11, 23))
        self.assertEqual(buckets[0][0], date(2026, 9, 7))

    def test_weeks_start_on_monday(self):
        days = [date(2026, 11, 22), date(2026, 11, 23), date(2026, 11, 29)]
        counts = dict(charts.solved_per_week(days, today=date(2026, 11, 29), weeks=2))
        self.assertEqual(counts[date(2026, 11, 16)], 1)
        self.assertEqual(counts[date(2026, 11, 23)], 2)

    def test_ignores_days_outside_the_window(self):
        buckets = charts.solved_per_week([date(2026, 6, 25)], today=date(2026, 11, 29), weeks=12)
        self.assertEqual(sum(count for _, count in buckets), 0)


class WeeklyChartTest(unittest.TestCase):
    def setUp(self):
        self.buckets = charts.solved_per_week(
            [date(2026, 11, 2), date(2026, 11, 3), date(2026, 11, 24)], today=date(2026, 11, 29), weeks=12
        )
        self.svg = charts.weekly_chart(self.buckets)

    def test_is_well_formed_svg(self):
        self.assertEqual(parse(self.svg).tag, f"{SVG}svg")

    def test_draws_one_bar_per_week_with_solved_problems(self):
        bars = list(parse(self.svg).iter(f"{SVG}rect"))
        self.assertEqual(len(bars), 2)

    def test_states_the_total_for_the_window(self):
        self.assertIn("Last 12 weeks: 3 problems", texts(parse(self.svg)))

    def test_shows_no_message_when_there_are_contributions(self):
        self.assertFalse(any("keyboard" in text for text in texts(parse(self.svg))))

    def test_empty_window_shows_a_message_instead_of_bars(self):
        empty = charts.weekly_chart(charts.solved_per_week([], today=date(2026, 11, 29), weeks=12))
        root = parse(empty)
        self.assertEqual(list(root.iter(f"{SVG}rect")), [])
        self.assertIn("12 quiet weeks. Your keyboard misses you.", texts(root))
        self.assertIn("Last 12 weeks: 0 problems", texts(root))

    def test_single_problem_is_singular(self):
        one = charts.weekly_chart(charts.solved_per_week([date(2026, 11, 24)], date(2026, 11, 29), 12))
        self.assertIn("Last 12 weeks: 1 problem", texts(parse(one)))


class TopicChartTest(unittest.TestCase):
    def test_lists_every_topic_by_share_with_percentages(self):
        svg = charts.topic_chart({"Graphs": 1, "Arrays & Hashing": 3, "Stack": 1})
        labels = texts(parse(svg))
        self.assertLess(labels.index("Arrays & Hashing"), labels.index("Graphs"))
        self.assertLess(labels.index("Graphs"), labels.index("Stack"))
        self.assertIn("60%  (3)", labels)
        self.assertIn("20%  (1)", labels)

    def test_draws_one_segment_per_topic_and_labels_only_wide_ones(self):
        root = parse(charts.topic_chart({"Arrays & Hashing": 18, "Graphs": 1, "Stack": 1}))
        segments = [rect for rect in root.iter(f"{SVG}rect") if rect.get("height") == str(charts.STACK_HEIGHT)]
        self.assertEqual(len(segments), 3)
        self.assertIn("90%", texts(root))
        self.assertNotIn("5%", texts(root))

    def test_gives_every_topic_a_different_color_starting_with_the_accent(self):
        colors = charts.soft_palette(17)
        self.assertEqual(colors[0], charts.ACCENT_COLOR)
        self.assertEqual(len(set(colors)), 17)

    def test_without_topics_it_still_draws_a_valid_chart(self):
        root = parse(charts.topic_chart({}))
        self.assertEqual(root.tag, f"{SVG}svg")
        self.assertEqual(list(root.iter(f"{SVG}rect")), [])

    def test_special_characters_in_topic_names_keep_the_svg_well_formed(self):
        svg = charts.topic_chart({"Arrays & Hashing": 2, "Heap / Priority Queue": 1, "A <b> 'c'": 1})
        labels = texts(parse(svg))
        self.assertIn("Arrays & Hashing", labels)
        self.assertIn("A <b> 'c'", labels)

    def test_mentions_uncategorized_problems(self):
        svg = charts.topic_chart({"Stack": 2}, uncategorized=3)
        self.assertIn("2 data structures and algorithms problems (3 not yet categorized)", texts(parse(svg)))


if __name__ == "__main__":
    unittest.main()
