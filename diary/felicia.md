# Diary - Felicia

## 2026-12-09

### What I did
We created our repo in Github and we also created our own files containing our diaries. We played the Yatzy game and found some bugs that we would like to change later. We also looked threw the Yatzy (app.py code) and found several things that we would like to change once we get more started.
### Decisions and reasons
We work on the same branch during the first three phases.

From phase 4 we plan to use separate branches.

We decided to write our own diaries to keep track of our work.
### Problems
We were a bit unsure about where to start and how to do the assignment.
### Commits
Added Felicia's diary (felicia.md)

## 2026-12-11

### What I did
- Ran the metrics, lint and coverage commands.
- Looked at the results from Radon and Complexipy to identify the most complex methods.
- Found that `YatzyApp.calc` had the highest cyclomatic and cognitive complexity.
- Saved the results in `metrics/before.txt`.
- Added the initial measurements to `REPORT.md`.
- Pushed both commits to GitHub.

### Decisions and reasons
- Saved the measurements before refactoring so we can compare them with the results afterwards.
- Kept the metrics and report in separate commits.

### Problems
- Had to spend some time understanding the different measurements and what the results meant.

### Commits
- `Created metrics file`
- `Documented initial measurements in report`


### 2026-12-15

### What I did
- Added characterisation tests for all Yatzy scoring categories.

- Added tests for the upper section bonus, including scores of exactly 63 and 64 points.

- Added a test for completing a full game and reaching the end screen.

- Temporarily changed the scoring code to check that the tests detected the change.

- Ran the tests and uv run poe check. All checks passed.

- Pushed my changes to the characterisation-scoring branch

### Decisions and reasons

- I wrote tests for all scoring categories to document how the game works before making changes.

- I added tests for both 63 and 64 points to show the current bonus behaviour.

- I kept the tests focused on the existing implementation because this is the characterisation phase. The bug will be fixed later.

### Problems

According to the Yatzy rules and the README, the player should get 50 points in bonus when the total score in the upper section is 63 points or more.

But the game only gives the bonus when the sum is HIGHER than 63. If the player gets exactly 63 points, no bonus is given. The bonus is only given from 64 points.

I added tests for both 63 and 64 points to show this problem. The tests show what the game does right now. We will fix this bug later.

**Commits:**

- Add scoring tests for Ones to Fours

- Add the last scoring tests for upper section

- Add scoring tests for pairs and three and four of a kind

- Add scoring and complete game characterisation tests

- Format scoring tests with Ruff

### 2026-12-15

### What I did
- Started Phase 3 – Refactoring.
- Moved the scoring code into a separate `scoring.py` file.
- Created a `Game` class in `game.py` to handle the game state and rules.
- Updated the application to work with the new files.
- Discussed how to divide the code between the different classes.
- Ran the tests and `uv run poe check`. All 34 tests passed.

### Decisions and reasons
- We decided to separate the scoring code from the game logic to make the code easier to understand.
- We created a `Game` class to keep track of the game and its rules.
- We made the changes step by step and ran the tests to make sure nothing broke.

### Problems
- We were unsure about how `scoring.py` and `game.py` should work together.
- We had to discuss which code should go in each file and how to organise everything.

### Commits
-  Move scoring to separate file
- Move game logic into separate Game class
- Added Phase 3 refactoring to Report