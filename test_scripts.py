"""Run from this folder with python -m unittest -v."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import quiz
from study_sessions import ask_minutes, split_time


class StudyTests(unittest.TestCase):
    def test_session_boundary(self):
        self.assertEqual(split_time(24), (0, 24))
        self.assertEqual(split_time(25), (1, 0))
        self.assertEqual(split_time(26), (1, 1))

    def test_custom_length(self):
        self.assertEqual(split_time(65, 20), (3, 5))

    def test_invalid_times(self):
        for minutes, length in [(-1, 25), (10, 0), (10, -5)]:
            with self.subTest(minutes=minutes, length=length):
                with self.assertRaises(ValueError):
                    split_time(minutes, length)

    def test_retry_then_default(self):
        with patch("builtins.input", side_effect=["oops", "0", ""]), patch("builtins.print"):
            self.assertEqual(ask_minutes("Length: ", 1, default=25), 25)


class QuizTests(unittest.TestCase):
    def test_answer_matching(self):
        self.assertEqual(quiz.score_answer("  DEF ", "def"), 1)
        self.assertEqual(quiz.score_answer("for", "while"), 0)

    def test_history_appends(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "scores.csv"
            quiz.save_score(2, 4, path)
            quiz.save_score(3, 4, path)
            rows = path.read_text(encoding="utf-8").splitlines()
            self.assertEqual([row.split(",")[1:] for row in rows], [["2", "4"], ["3", "4"]])

    def test_blank_response_keeps_score_private(self):
        responses = [answer for _, answer in quiz.cards] + [""]
        with patch("builtins.input", side_effect=responses), patch("builtins.print"):
            with patch("quiz.save_score") as save:
                quiz.run_quiz()
                save.assert_not_called()


if __name__ == "__main__":
    unittest.main()
