# Split a study budget into 25-minute sessions, excluding breaks.
minutes = int(input("Study minutes available: "))

if minutes < 0:
    print("Enter zero or more minutes.")
else:
    sessions = minutes // 25
    leftover = minutes % 25
    print("Full sessions:", sessions)
    print("Minutes left:", leftover)
