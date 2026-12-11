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