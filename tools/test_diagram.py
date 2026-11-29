import unittest
import xml.etree.ElementTree as ET

import charts
import diagram

SVG = "{http://www.w3.org/2000/svg}"


class PipelineDiagramTest(unittest.TestCase):
    def setUp(self):
        self.root = ET.fromstring(diagram.pipeline_diagram())
        self.texts = [element.text for element in self.root.iter(f"{SVG}text")]

    def test_is_well_formed_svg(self):
        self.assertEqual(self.root.tag, f"{SVG}svg")

    def test_has_one_card_per_step_in_order(self):
        titles = [step.title for step in diagram.STEPS]
        self.assertEqual([text for text in self.texts if text in titles], titles)

    def test_separates_neetcode_from_the_automation(self):
        self.assertIn(diagram.NEETCODE_LABEL, self.texts)
        self.assertIn(diagram.AUTOMATION_LABEL, self.texts)

    def test_only_the_automation_uses_the_accent_color(self):
        accent_cards = [
            card for card in self.root.iter(f"{SVG}rect")
            if card.get("fill") == charts.ACCENT_COLOR and card.get("height") == str(diagram.CARD_HEIGHT)
        ]
        self.assertEqual(len(accent_cards), sum(1 for step in diagram.STEPS if not step.by_neetcode))


if __name__ == "__main__":
    unittest.main()
