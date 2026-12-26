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


def run_quiz():
    score = 0
    for question, answer in cards:
        response = input(question + " ")
        if score_answer(response, answer):
            score += 1
            print("Correct!")
        else:
            print("Answer:", answer)
    print(f"Score: {score}/{len(cards)}")
    if input("Save this score? [y/N] ").strip().lower() in ("y", "yes"):
        try:
            path = Path.home() / "messing777-quiz-scores.csv"
            save_score(score, len(cards), path)
            print(f"Saved to {path}")
        except (OSError, RuntimeError):
            print("Couldn't save the score. Check your home folder permissions.")


if __name__ == "__main__":
    try:
        run_quiz()
    except EOFError:
        print("\nNo score saved.")
