from random import randint


def play():
    target = randint(1, 20)
    attempts = 0
    print("Guess a number from 1 to 20. Type q to quit.")

    while True:
        try:
            entry = input("Guess: ").strip().lower()
        except EOFError:
            print()
            break
        if entry == "q":
            print("The number was", target)
            break

        try:
            guess = int(entry)
        except ValueError:
            print("Enter a whole number.")
            continue

        if not 1 <= guess <= 20:
            print("Stay between 1 and 20.")
            continue

        attempts += 1
        if guess < target:
            print("Too low.")
        elif guess > target:
            print("Too high.")
        else:
            print("Correct! Attempts:", attempts)
            break


if __name__ == "__main__":
    play()
