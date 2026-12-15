from helper import hold, roll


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
