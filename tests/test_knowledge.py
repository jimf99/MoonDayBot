import json
import unittest
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
KNOWLEDGE_DIR = BASE_DIR / "knowledge"


class KnowledgeTests(unittest.TestCase):
    def load_json(self, name):
        with (KNOWLEDGE_DIR / name).open("r", encoding="utf-8") as file:
            return json.load(file)

    def test_moon_day_knowledge_is_complete(self):
        data = self.load_json("moon_day.json")
        self.assertEqual(data["date"], "July 20")
        self.assertGreaterEqual(len(data["goals"]), 3)

    def test_rover_knowledge_has_source(self):
        data = self.load_json("rovers.json")
        self.assertTrue(data["source"].startswith("https://"))
        self.assertGreaterEqual(len(data["architecture"]), 3)

    def test_quiz_questions_have_valid_answers(self):
        questions = self.load_json("quiz.json")
        self.assertGreaterEqual(len(questions), 3)
        for question in questions:
            self.assertEqual(len(question["options"]), 4)
            self.assertIn(question["answer"], question["options"])
            self.assertTrue(question["fact"])


if __name__ == "__main__":
    unittest.main()
