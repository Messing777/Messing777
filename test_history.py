"""Checks for quiz score history."""

import contextlib
import io
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

from quiz import save_score
from quiz_history import read_scores, show_history


class HistoryTests(unittest.TestCase):
    def setUp(self):
        self.folder = TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.path = Path(self.folder.name) / "scores.csv"

    def output(self):
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            show_history(self.path)
        return stream.getvalue()

    def test_read_current_quiz_format(self):
        save_score(2, 4, self.path)
        save_score(4, 4, self.path)
        self.assertEqual(read_scores(self.path), ([(date.today(), 2, 4), (date.today(), 4, 4)], 0))
        self.assertIn("Overall accuracy: 75.0%", self.output())

    def test_no_file(self):
        self.assertIn("No saved scores yet", self.output())
        self.assertFalse(self.path.exists())

    def test_skips_bad_rows_and_preserves_file(self):
        original = ("2026-02-28,1,2\n2026-02-30,1,2\n"
                    "2026-02-28,3,2\n2026-02-28,0,0\n"
                    "2026-02-28,-1,3\nmalformed\n\n2026-03-01,0,2\n")
        self.path.write_text(original, encoding="utf-8")
        scores, skipped = read_scores(self.path)
        self.assertEqual(len(scores), 2)
        self.assertEqual(skipped, 5)
        self.assertIn("Skipped 5 invalid row(s)", self.output())
        self.assertEqual(self.path.read_text(encoding="utf-8"), original)

    def test_recent_scores_and_weighted_accuracy(self):
        self.path.write_text("2026-02-28,1,1\n" * 10 + "2026-03-01,0,10\n", encoding="utf-8")
        output = self.output()
        self.assertEqual(output.count("2026-02-28: 1/1"), 9)
        self.assertIn("Saved attempts: 11", output)
        self.assertIn("Overall accuracy: 50.0%", output)

    def test_invalid_encoding(self):
        self.path.write_bytes(b"\xff")
        self.assertIn("Couldn't read your score file", self.output())
        self.assertEqual(self.path.read_bytes(), b"\xff")

    def test_broken_quote_does_not_hide_next_attempt(self):
        self.path.write_text('"broken\n2026-03-01,2,2\n', encoding="utf-8")
        self.assertEqual(read_scores(self.path), ([(date(2026, 3, 1), 2, 2)], 1))
