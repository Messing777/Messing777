"""Split study time into full sessions. Leave breaks out of the budget."""


def split_time(minutes, length=25):
    """Return the number of sessions and the minutes left over.

    >>> split_time(65)
    (2, 15)
    >>> split_time(60, 20)
    (3, 0)
    >>> split_time(12, 30)
    (0, 12)
    >>> split_time(0)
    (0, 0)
    """
    if minutes < 0 or length <= 0:
        raise ValueError("Time cannot be negative and sessions must be positive.")
    return divmod(minutes, length)


def ask_minutes(prompt, minimum, default=None):
    while True:
        try:
            text = input(prompt).strip()
        except EOFError:
            print()
            return default
        if not text and default is not None:
            return default
        try:
            value = int(text)
            if value >= minimum:
                return value
        except ValueError:
            pass
        print(f"Enter a whole number of at least {minimum}.")


if __name__ == "__main__":
    minutes = ask_minutes("Study minutes available: ", 0)
    if minutes is None:
        raise SystemExit
    length = ask_minutes("Minutes per session [25]: ", 1, default=25)
    sessions, leftover = split_time(minutes, length)
    print("Full sessions:", sessions)
    print("Minutes left:", leftover)
