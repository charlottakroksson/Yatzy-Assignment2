# Diary – Charlotta

## 2026-12-09

### What I did
- Created our shared GitHub repository.
- Cloned the Yatzy project and configured the Git remotes.
- Installed the dependencies and started the game.
- Read through the assignment instructions and explored the project structure.
- Created a folder for our individual diaries.
- Played the Yatzy game and discussed some bugs. 

### Decisions and reasons

- Work together on the main branch during the first three phases.
- Use separate branches from phase 4 to work on our individual parts.
- Keep separate diaries to document our individual contributions.

### Problems
- No major problems, just trying to figure out what we need to do and how to get started 

### Commits
- Add Charlotta's diary 

## 2026-12-10 - 2026-12-11 

### What I did
- Continued reviewing the original Yatzy code.
- Investigated layers, code smells, testability and potential bugs.
- Identified four potential bugs related to score calculation.
- Documented the findings in the "What we found" section in REPORT.md.

### Decisions and reasons
- Used tables to document code smells and potential bugs to make the findings easier to read.
- Included line references to make it easier to locate the problems in the original code.

### Problems
I found it most difficult to identify the different layers because the responsibilities were already mixed together in the original code. This made it difficult to understand the structure of the program. It also helped me realise the importance of having a clear separation between layers from the beginning.

### Commits
- Add What we found from the original Yatzy code in REPORT.md

## 2026-12-14 - 2026-12-15

### What I did

- Created a separate branch called `tests/gameplay`.
- Added a total of 15 characterisation tests.
- Added tests for rolling and holding dice.
- Added tests for refused moves and their status messages.
- Added tests for the initial game state and the flow of a round.
- Increased the test coverage from 66% to 75% and checked it again after adding additional tests but still 75%.
- Temporarily changed the number of rolls to check that the tests detected the change.
- Restored the original code and ran `uv run poe check`. All checks passed.
- Pushed my changes to the `tests/gameplay` branch.

### Decisions and reasons

- I divided the tests into different categories to keep them organised.
- I made separate commits for each category to make the changes easier to follow.
- I used `print()` to understand the current behaviour before writing assertions.
- I decided to keep the additional tests even though they did not increase the test coverage.


#### Imports and formatting

- I had some issues with imports and formatting. I realised that passing tests is only one part of checking code quality.

#### Test coverage

- I expected the additional tests to increase the test coverage, but it remained at 75%.
- When I temporarily changed the number of rolls from three to two, the new game test failed.
- This helped me realise that a test can still be useful even if it does not increase the coverage.

### Commits

- Create gameplay test file
- Add rolling tests
- Add holding tests
- Add refused move tests
- Add round flow tests
- Add new game test
- Extend holding tests

## 2026-12-17

## What I did

Worked together with Felicia on separating the different responsibilities in the Yatzy application.

Moved the scoring logic into scoring.py.

Created a separate Game class in game.py to handle the game state and rules.

Updated app.py to work with the new structure.

Ran the checks throughout the refactoring to make sure the behaviour remained unchanged.

Confirmed that all 34 tests passed.

### Decisions and reasons

We decided to work together during Phase 3 because the changes affected several parts of the application.

We discussed which responsibilities belong in Scoring, Game and App.

We made changes in small steps to reduce the risk of breaking the existing functionality.

We kept the existing behaviour and left the bug fixes for Phase 4.

### Problems

It was sometimes difficult to decide which parts of the code belonged in the game logic and which belonged in the user interface. Working through this together helped me better understand the importance of separating responsibilities and how this can make the code easier to understand and maintain.

### Commits

- Move scoring to separate file
- Update report with additional text
- Move game logic into separate Game class
- Added Phase 3 refactoring in Report