# Hey, I'm Messing777

I'm a first-year computer science student learning Python. I like games, and with exams coming up, a couple of my projects are about studying too.

## What I'm working on

- [Guess the number](https://github.com/Messing777/Messing777/blob/main/guess.py) picks a number from 1 to 20. Five guesses are enough if you keep picking the middle of the range.
- [Study session calculator](https://github.com/Messing777/Messing777/blob/main/study_sessions.py) tells me how many study sessions I can fit in before class. If I've got 65 minutes, that's two 25-minute sessions and 15 minutes to spare.
- [CS flashcards](https://github.com/Messing777/Messing777/blob/main/quiz.py) is a four-question quiz. One question asks what `65 % 25` gives you. That's how the study calculator finds those 15 spare minutes.

Press Enter for a 25-minute session or type your own length. The quiz asks before saving a score. If you choose yes, it adds the date, number of correct answers and total number of questions to `messing777-quiz-scores.csv` in your home folder. Your answers stay out of the file. Run the history viewer to see your last ten saved scores and your accuracy across all saved questions.

## Running the scripts

Download the file you want and run its command from the same folder. All you need is Python 3.10 or newer. The tests were run with Python 3.12.

```sh
python guess.py
python study_sessions.py
python quiz.py
python quiz_history.py
```

## Make your own flashcards

The electrical deck is a small example of a quiz for revision. Download `electrical.csv` and `quiz.py` into the same folder and run:

```sh
python quiz.py --deck electrical.csv
```

You can make another deck in a spreadsheet or text editor. Save it as UTF-8 CSV with a `question,answer` header. Quote a field if it contains a comma. Answers are compared without worrying about capitalization or spaces at the ends. The optional score history combines all saved decks.

## Tests

Download the repository and run `python -m unittest -v` from its folder. The tests check input handling, quiz scoring, custom decks and score file recovery. They use temporary files, so they won't touch your own quiz results.

If you find a bug, include what you entered, what you expected and what actually happened. I'm using AI assistance with the code and tests as I learn.

[CS50's Python lessons](https://cs50.harvard.edu/python/weeks/) cover the basics behind these scripts.
