import argparse
import csv
from datetime import date
from pathlib import Path

# Add your own (question, answer) pairs to this list.
cards = [
    ("How many bits are in a byte?", "8"),
    ("Which Python keyword starts a function definition?", "def"),
    ("What is 65 % 25 in Python?", "15"),
    ("Which Python loop repeats while a condition is true?", "while"),
]


def score_answer(response, answer):
    if response.strip().lower() == answer.lower():
        return 1
    return 0


def save_score(score, total, path):
    with path.open("a", encoding="utf-8") as history:
        history.write(f"{date.today()},{score},{total}\n")


def load_cards(path):
    """Read a question,answer CSV file, with an optional header."""
    loaded = []
    with path.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.reader(file, strict=True):
            if not row:
                continue
            if not loaded and row == ["question", "answer"]:
                continue
            if len(row) != 2 or not all(field.strip() for field in row):
                raise ValueError("Each card needs a question and an answer.")
            question, answer = row
            loaded.append((question.strip(), answer.strip()))
    if not loaded:
        raise ValueError("The deck has no cards.")
    return loaded


def run_quiz(deck=None):
    if deck is None:
        deck = cards
    score = 0
    for question, answer in deck:
        response = input(question + " ")
        if score_answer(response, answer):
            score += 1
            print("Correct!")
        else:
            print("Answer:", answer)
    print(f"Score: {score}/{len(deck)}")
    if input("Save this score? [y/N] ").strip().lower() in ("y", "yes"):
        try:
            path = Path.home() / "messing777-quiz-scores.csv"
            save_score(score, len(deck), path)
            print(f"Saved to {path}")
        except (OSError, RuntimeError):
            print("Couldn't save the score. Check your home folder permissions.")


def main():
    parser = argparse.ArgumentParser(description="Quiz yourself with short flashcards.")
    parser.add_argument("--deck", type=Path, help="read questions from a question,answer CSV file")
    args = parser.parse_args()
    try:
        deck = load_cards(args.deck) if args.deck else cards
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.error(str(error))
    try:
        run_quiz(deck)
    except EOFError:
        print("\nNo score saved.")


if __name__ == "__main__":
    main()
