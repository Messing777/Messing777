# Learning Python through small projects

I'm a computer science student interested in games and tools that make studying easier.

## How many study sessions fit before class?

[Study sessions](https://github.com/sdasdwasd1234/sdasdwasd1234/blob/main/study_sessions.py) splits a whole number of study minutes into 25-minute blocks. Leave out break time when entering your budget.

Run `python study_sessions.py` with Python 3. Try **65** minutes. You get **2 full sessions** and **15 minutes left**. The `//` operator counts complete blocks and `%` gives the remainder.

Try 24 minutes, then 25. What changes when you cross the first full block?

## Two games to try in the terminal

Download the Python files and run these commands from the folder where you saved them. Both games use only Python 3's standard library.

| Game | Command | Try this |
| --- | --- | --- |
| [Guess the number](https://github.com/sdasdwasd1234/sdasdwasd1234/blob/main/guess.py) | `python guess.py` | Start with 10. Use each hint to cut the remaining range in half. Can you win in five guesses? |
| [CS flashcards](https://github.com/sdasdwasd1234/sdasdwasd1234/blob/main/quiz.py) | `python quiz.py` | Add a fifth question to `cards`. Check that the maximum score changes automatically. |

## Learning path

| Step | Project | New skill |
| --- | --- | --- |
| 1 | Study sessions | Read input, calculate and handle negative numbers |
| 2 | Custom session lengths | Write a function and retry invalid input with a loop |
| 3 | Number guessing game | Generate a random target and track guesses |
| 4 | Flashcard quiz | Store questions in a list and test the scoring function |
| 5 | Revision tracker | Save quiz scores to a CSV file and read them back |

Course reference: [Harvard CS50P](https://cs50.harvard.edu/python/weeks/)
