"""Tests for reading user-supplied quiz decks."""

import contextlib
import csv
import os
import subprocess
import sys
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from quiz import load_cards, run_quiz


class DeckTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "sample.csv"

    def test_header_quotes_and_bom(self):
        self.path.write_text('question,answer\n"2, 4, 6, next?",8\n"capital of Kerala?",Thiruvananthapuram\n',
                             encoding="utf-8-sig")
        self.assertEqual(load_cards(self.path), [("2, 4, 6, next?", "8"),
                                                  ("capital of Kerala?", "Thiruvananthapuram")])

    def test_headerless_file(self):
        self.path.write_text("  What is 3 squared? , 9 \n", encoding="utf-8")
        self.assertEqual(load_cards(self.path), [("What is 3 squared?", "9")])

    def test_malformed_files(self):
        for text in ("", "question,answer\n", "question\n", "Q,\n", "Q,A,extra\n", '"broken,A\n'):
            with self.subTest(text=text):
                self.path.write_text(text, encoding="utf-8")
                with self.assertRaises((ValueError, csv.Error)):
                    load_cards(self.path)

    def test_quiz_uses_the_new_deck_and_does_not_save_on_no(self):
        self.path.write_text("Q1,1\nQ2,2\n", encoding="utf-8")
        result = io.StringIO()
        with patch("builtins.input", side_effect=["1", "wrong", "n"]):
            with patch("quiz.save_score") as save, contextlib.redirect_stdout(result):
                run_quiz(load_cards(self.path))
                save.assert_not_called()
        self.assertIn("Score: 1/2", result.getvalue())

    def test_deck_total_used_when_saving(self):
        with patch("builtins.input", side_effect=["1", "y"]), patch("quiz.save_score") as save:
            with patch("builtins.print"), patch("quiz.Path.home", return_value=self.path.parent):
                run_quiz([("Q", "1")])
        save.assert_called_once_with(1, 1, self.path.parent / "messing777-quiz-scores.csv")

    def test_cli_reads_custom_deck(self):
        self.path.write_text("What is 2 + 2?,4\n", encoding="utf-8")
        script = Path(__file__).with_name("quiz.py")
        command = [sys.executable, str(script), "--deck", str(self.path)]
        result = subprocess.run(command, input="4\nn\n", text=True, capture_output=True, timeout=5,
                                env={**os.environ, "HOME": str(self.path.parent), "USERPROFILE": str(self.path.parent)})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Score: 1/1", result.stdout)
        self.assertFalse((self.path.parent / "messing777-quiz-scores.csv").exists())
        self.path.write_text("broken\n", encoding="utf-8")
        result = subprocess.run(command, input="", text=True, capture_output=True, timeout=5)
        self.assertEqual(result.returncode, 2)
        self.assertIn("Each card needs a question and an answer.", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
