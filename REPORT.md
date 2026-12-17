# Assignment 2: *Group 11 - Charlotta Kroksson & Felicia Hornesjö*

<!--
The group's report: 1–2 pages, in your own words. Keep the headings, and replace each comment with your text.
Write as you go: notes from each phase are much easier to turn into a report than memory. PLAYBOOK.md says what
each phase asks you to note down.
-->

| Member | Part |
|---|---|
| *Charlotta Kroksson* | *scoring, game or app* |
| *Felicia Hornesjö* | *scoring, game or app*|


## What we found

<!--
Phase 1. The code as you got it: the four layers (scoring, dice, state, user interface) and where in the code each
one is, the smells you found (by name, with the line), what makes the code hard to test, and
the bugs you found by playing and by reading.
-->

### Layers
The original implementation consists of two classes, `EndScreen` and `YatzyApp`. One weakness of the original code is the lack of a clear separation between layers, as several responsibilities are mixed together within the `YatzyApp` class.

Although the layers are not clearly separated, three main areas of responsibility can be identified: user interface (App), game logic and game state (Game), and score calculation (Scoring).

One example of mixed responsibilities can be found in the `action_score()` method (lines 238–281), where all three areas of responsibility can be identified.

The method starts by retrieving information from the user interface using `query_one()` and `cursor_row` (lines 239–241), which is part of App. On lines 251–258, the game rules are checked, which is part of Game. However, the same lines also contain calls to the `show()` method to update the user interface when a game rule is violated.

On lines 266–269, the game state is changed to prepare for the next turn, followed by another update of the user interface on line 270. Finally, the bonus rule is applied and the total score is updated (lines 279–280), which is part of Scoring, before the end screen is displayed using `push_screen()` on line 281.

When looking more closely at the `show()` method itself (lines 286–342), we can also see how two different responsibilities are mixed together. Lines 325 and 327 handle the scoring logic by checking the bonus condition and adding the bonus points to the total score, while line 326 handles the presentation of the bonus points, including the formatting and colour of the text.

The lack of separation between these responsibilities makes the code difficult to follow and understand. It also makes it more difficult to maintain, debug and test each part independently.

However, a method that we consider to have a more clearly defined responsibility is `calc()` (lines 177–236), as it only handles score calculation and returns the result. It does not depend on the user interface or change the game state.

### Code smells



| Code smell | Location in code | Observation | Impact |
| --- | --- | --- | --- |
| Poor naming | `__init__()` (lines 100–103), `action_roll()` (lines 156–159) | Several variable names, such as `d`, `h`, `r` and `sc`, are too short and do not clearly describe what the variables represent. | This makes the code harder to read, understand and maintain, both for other developers and for the original developer when returning to the code after some time. |
| Duplicated code | `__init__()` (lines 100–104), `new_game()` (lines 137–141) | The same code is repeated in both methods when setting the initial game state. | This makes the code harder to maintain because changes need to be made in multiple places. |
| Long and complex methods | `calc()` (lines 177–236), `action_score()` (lines 238–281), `show()` (lines 286–342) | Several methods are long and contain many loops and conditions. | This makes the code harder to read, understand and debug. |
| Magic numbers | `action_score()` (lines 279–281), `show()` (lines 325–327) | Magic numbers, such as `63` and `50`, are used in several places without clearly explaining what they represent. | This makes the code harder to read and understand. It also makes maintenance more difficult because the values need to be changed in multiple places. |
| Potential dead code | `old_bonus()` (lines 344–348) | The `old_bonus()` method appears to be unused, as the bonus calculation is already handled in other methods. | Keeping unused code makes the code harder to understand and maintain. |

### Testability
The lack of separation between responsibilities also affects the testability of the program. Since the game logic and the user interface are mixed together, it is difficult to test them separately. This makes it harder to know if the program still works correctly after changes are made to the code.

Another example is the use of random.randint() (line 158), which makes testing harder because we can get different dice values each time we run a test.

However, the calc() method (lines 177–236) is easier to test because we can choose the input values and know what result to expect.

### Bugs
| Bugs | Location in code | Observation | Impact |
| --- | --- | --- | --- |
| Bonus calculation | `action_score()` (lines 279–281), `show()` (lines 325–327) | The player should receive 50 bonus points when reaching 63 points or more in the upper section. | The player does not receive the bonus when reaching exactly 63 points because the condition requires more than 63 points. |
| One pair | `calc()` (lines 194–198) | If there are two pairs, the player should receive points for the highest pair. | The program automatically selects the lowest pair instead of the highest pair. |
| Two pairs | `calc()` (lines 199–208) | The player should only receive points for two pairs with different dice values. | The program counts four of a kind as two pairs and incorrectly awards points. |
| Full house | `calc()` (lines 227–230) | The player should only receive points for three dice of one value and two dice of another value. | The program also accepts five dice of the same value, even though a full house requires two different dice values. |


### Initial measurements

**Cyclomatic Complexity**

The average cyclomatic complexity is 6.35 (grade B). The highest value is 41 (grade F), found in `YatzyApp.calc`.

**Cognitive Complexity**

The average cognitive complexity is 8.13. The highest value is 53, also found in `YatzyApp.calc`. The method `YatzyApp.show` has the second-highest value at 29.

**Other measurements**

The maintainability index for `app.py` is 20.31. The `src` directory has 354 lines of code, of which 315 are source lines. The test coverage is 66%, with one test.

The results show some of the code's complexity, size and test coverage, but they don't tell us everything about the code. We will compare these numbers with the results after refactoring.

## How we worked
### Phase 2

We divided the work to save time. Each of us focused mainly on our own part, but we worked closely together and followed each other's progress. This helped us work more efficiently while still understanding the whole project.

Charlotta focused on gameplay and added 15 characterisation tests for rolling, holding, refused moves and game flow. After first coverage check the tests increased the coverage from 66% to 75%. Some additional tests did not increase the coverage, which helped us realise that testing different behaviours can be just as important as increasing the coverage percentage.

Felicia focused on the Yatzy scoring and added characterisation tests for all scoring categories. She also tested the upper section bonus and a full game. As we had already noticed in Phase 1, the game does not give the 50 point bonus when the player gets exactly 63 points. The tests confirmed this behaviour.

We also merged our branches into `main` so that all our tests were included. After the merge, we ran the checks and confirmed that all 34 tests passed. The total test coverage was 91%.

### Phase 3
In Phase 3, we separated the game logic, scoring logic and user interface into three different files. We moved the scoring calculations into `scoring.py` and created a `Game` class in `game.py` to handle the game state and rules. We then updated `app.py` to communicate with the `Game` class and focus on displaying the game and handling user input. Throughout the refactoring, we kept the existing behaviour unchanged and verified that all 34 tests still passed.

<!--
Phases 2–4, in short: the characterisation tests, how you split the code into three parts and what the boundaries
between them are (the names of the functions and the data they pass), and what each of you did with your part.
Refer to commits where it helps. Say which bugs you fixed, and how the test came first.
-->

## The numbers before and after

<!--
Phase 6. The measurements at the tags before and after (and extra, if you did phase 7), in a table: cyclomatic and
cognitive complexity (the average, and the worst function), maintainability index, lines of code, number of
functions, number of tests and coverage. Say how to repeat them: the tags and the command. Then say what the numbers
show, and what they do not.
-->

| Measure | `before` | `after` |
|---|---|---|
|Cyclomatic complexity (average) |6.35 (B) | |
|Cyclomatic complexity (worst function) | 41, YatzyApp.calc (F)	|  |
|Cognitive complexity (average) | 8.13  |
|Cognitive complexity (worst function) | 53, YatzyApp.calc |  |
|Maintainability index | 20.31 |  |
|Lines of code | 354 |  |
|Number of functions |	15	|  |
| Number of tests |	1 |   |	
|Test coverage	| 66% |  |

## The new feature

<!-- Phase 5. What it does, why you chose it, and how TDD went: the first test, and what the tests drove. -->

## Extra improvement (optional)

<!--
Phase 7, if you did it. What you changed to improve the metrics further, the numbers at the tag extra, and whether
the code got better or only the numbers did. Delete this section if you did not do phase 7.
-->

## What we take with us

<!-- What you learned as a group: what worked, what you would do differently, and what surprised you. -->
