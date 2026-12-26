"""Exercise the scripts as a user would, with a temporary home directory."""

import os
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import quiz


class TerminalTests(unittest.TestCase):
    def run_script(self, filename, text):
        with TemporaryDirectory() as home:
            result = subprocess.run(
                [sys.executable, str(Path(__file__).with_name(filename))],
                input=text, capture_output=True, text=True, timeout=5,
                cwd=home, env={**os.environ, "HOME": home, "USERPROFILE": home},
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse((Path(home) / "messing777-quiz-scores.csv").exists())
            return result.stdout

    def test_default_length_at_end_of_input(self):
        output = self.run_script("study_sessions.py", "65\n")
        self.assertIn("Full sessions: 2", output)
        self.assertIn("Minutes left: 15", output)

    def test_quiz_without_save_response(self):
        answers = "".join(answer + "\n" for _, answer in quiz.cards)
        output = self.run_script("quiz.py", answers)
        self.assertIn(f"Score: {len(quiz.cards)}/{len(quiz.cards)}", output)

    def test_empty_input(self):
        for filename in ("study_sessions.py", "quiz.py", "guess.py"):
            with self.subTest(filename=filename):
                self.run_script(filename, "")

    def test_invalid_guesses_do_not_count(self):
        import guess

        guesses = ["bad", "0", "21", "9", "11", "10"]
        with patch("guess.randint", return_value=10):
            with patch("builtins.input", side_effect=guesses), patch("builtins.print") as output:
                guess.play()
        output.assert_any_call("Too low.")
        output.assert_any_call("Too high.")
        output.assert_any_call("Correct! Attempts:", 3)
