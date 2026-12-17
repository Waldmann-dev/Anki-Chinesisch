import unittest

from anki_chinese_server import check_cards, _draft_context, skill_resource, rules_resource


class CardChecks(unittest.TestCase):
    def card(self, **kw):
        card = {"concept_id": "ma", "card_type": "grammar_position",
                "learning_target": "position", "front": "Where do you put 吗 (ma) in a question?",
                "back": "At the end.", "example": "你好吗？ (nǐ hǎo ma?) — How are you?",
                "examples_known": True}
        card.update(kw)
        return card

    def test_good_draft_still_not_import_ready(self):
        report = check_cards([self.card()])
        self.assertEqual(report["formal_errors"], 0)
        self.assertFalse(report["import_ready"])
        self.assertIn("grammar_usage", report["coverage"][0]["not_in_submitted_batch"])

    def test_terminology(self):
        report = check_cards([self.card(front="What is the technical term for 吗 (ma)?")])
        self.assertIn("terminology", [i["code"] for i in report["issues"]])

    def test_missing_pinyin(self):
        report = check_cards([self.card(front="Where do you put 吗?")])
        self.assertIn("grammar_pinyin", [i["code"] for i in report["issues"]])

    def test_audio_timing_and_placement(self):
        report = check_cards([self.card(card_type="pinyin_to_audio",
            audio={"voice": "Alice", "label": "Listen", "placement": "front",
                   "combined": True, "pause_seconds": 0.5})])
        codes = [i["code"] for i in report["issues"]]
        self.assertIn("speaking_audio", codes)
        self.assertIn("audio_pause", codes)
        self.assertIn("audio_unverified", codes)

    def test_sources(self):
        self.assertIn("name: anki-chinese", skill_resource())
        self.assertIn("Active Recall", rules_resource())
        self.assertIn("source_material", _draft_context("hello", "", [], [], "create"))


if __name__ == "__main__":
    unittest.main()
