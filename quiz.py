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


if __name__ == "__main__":
    run_quiz()
