"""Read the results saved by quiz.py."""

import csv
from datetime import date
from pathlib import Path


def read_scores(path):
    """Return valid (date, correct, total) rows and a count of skipped rows."""
    scores = []
    skipped = 0
    with path.open(encoding="utf-8-sig", newline="") as file:
        for line in file:
            if not line.strip():
                continue
            try:
                day, correct, total = next(csv.reader([line], strict=True))
                day = date.fromisoformat(day)
                correct = int(correct)
                total = int(total)
                if total <= 0 or not 0 <= correct <= total:
                    raise ValueError
            except (ValueError, csv.Error):
                skipped += 1
                continue
            scores.append((day, correct, total))
    return scores, skipped


def show_history(path):
    try:
        scores, skipped = read_scores(path)
    except FileNotFoundError:
        print("No saved scores yet. Run quiz.py and choose to save your score.")
        return
    except (OSError, UnicodeError, csv.Error):
        print("Couldn't read your score file.")
        return

    if scores:
        print("Recent attempts (up to 10):")
        for day, correct, total in scores[-10:]:
            print(f"{day}: {correct}/{total}")
        correct = sum(row[1] for row in scores)
        total = sum(row[2] for row in scores)
        print(f"Saved attempts: {len(scores)}")
        print(f"Overall accuracy: {correct / total:.1%}")
    else:
        print("No valid scores yet.")

    if skipped:
        print(f"Skipped {skipped} invalid row(s). Your file was not changed.")


if __name__ == "__main__":
    show_history(Path.home() / "messing777-quiz-scores.csv")
