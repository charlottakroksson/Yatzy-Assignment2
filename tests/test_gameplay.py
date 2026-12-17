from helper import choose, hold, roll


# Rolling
def test_first_roll(play):
    screen = play([1, 2, 3, 4, 5], roll())

    assert screen.dice == [1, 2, 3, 4, 5]
    assert "Rolls ● ● ○" in screen.info


def test_second_roll(play):
    screen = play([1, 2, 3, 4, 5, 2, 3, 4, 5, 6], roll() + roll())

    assert screen.dice == [2, 3, 4, 5, 6]
    assert "Rolls ● ○ ○" in screen.info


def test_third_roll(play):
    screen = play([1, 2, 3, 4, 5, 2, 3, 4, 5, 6, 3, 4, 5, 6, 1], roll() + roll() + roll())

    assert screen.dice == [3, 4, 5, 6, 1]
    assert "Rolls ○ ○ ○" in screen.info


# Holding
def test_hold_die(play):
    screen = play([1, 2, 3, 4, 5], roll() + hold(1))

    assert screen.held == [True, False, False, False, False]


def test_release_die(play):
    screen = play([1, 2, 3, 4, 5], roll() + hold(1) + hold(1))

    assert screen.held == [False, False, False, False, False]


def test_keep_held_die(play):
    screen = play([1, 2, 3, 4, 5, 3, 4, 5, 6], roll() + hold(1) + roll())

    assert screen.dice == [1, 3, 4, 5, 6]
    assert screen.held == [True, False, False, False, False]


def test_hold_multiple_dice(play):
    screen = play([1, 2, 3, 4, 5], roll() + hold(1, 3, 5))

    assert screen.held == [True, False, True, False, True]


def test_roll_with_all_dice_held(play):
    screen = play([1, 2, 3, 4, 5], roll() + hold(1, 2, 3, 4, 5) + roll())

    assert screen.dice == [1, 2, 3, 4, 5]
    assert screen.held == [True, True, True, True, True]
    assert "Rolls ● ○ ○" in screen.info
    assert screen.status == "Hold dice with 1-5 and roll again, or score."


# Refused moves
def test_score_before_rolling(play):
    screen = play([], choose("Chance"))

    assert screen.status == "Roll the dice first."


def test_hold_before_rolling(play):
    screen = play([], hold(1))

    assert screen.status == "Roll the dice first."


def test_fourth_roll_refused(play):
    screen = play([1, 2, 3, 4, 5, 2, 3, 4, 5, 6, 3, 4, 5, 6, 1], roll() + roll() + roll() + roll())

    assert screen.status == "No rolls left: choose a category and press enter."


def test_hold_after_third_roll(play):
    screen = play([1, 2, 3, 4, 5, 2, 3, 4, 5, 6, 3, 4, 5, 6, 1], roll() + roll() + roll() + hold(1))

    assert screen.status == "No rolls left: choose a category."


def test_score_in_used_category(play):
    screen = play(
        [1, 2, 3, 4, 5, 2, 3, 4, 5, 6],
        roll() + choose("Chance") + roll() + choose("Chance"),
    )

    assert screen.status == "Chance is already used. Choose another category."


# Round flow
def test_round_flow(play):
    screen = play(
        [1, 2, 3, 4, 5, 3, 4, 5, 6],
        roll() + hold(1) + roll() + choose("Chance"),
    )

    assert screen.scores["Chance"] == "19"
    assert screen.scores["Total"] == "19"
    assert "Round 2 of 15" in screen.info
    assert "Rolls ● ● ●" in screen.info
    assert screen.status == "Chance: 19 points."


# New game
def test_new_game(play):
    screen = play([], [])

    assert "Round 1 of 15" in screen.info
    assert "Rolls ● ● ●" in screen.info
    assert screen.dice == [0, 0, 0, 0, 0]
    assert screen.held == [False, False, False, False, False]
    assert screen.scores["Total"] == "0"
