"""Characterisation tests for scoring in Yatzy."""

from helper import choose, roll

def test_ones_score(play):
    screen = play([1, 1, 2, 3, 4], roll() + choose("Ones"))

    assert screen.scores["Ones"] == "2"

def test_twos_score(play):
    screen = play([2, 2, 2, 3, 4], roll() + choose("Twos"))

    assert screen.scores["Twos"] == "6"

def test_threes_score(play):
    screen = play([3, 3, 3, 4, 5], roll() + choose("Threes"))

    assert screen.scores["Threes"] == "9"

def test_fours_score(play):
    screen = play([4, 4, 4, 4, 2], roll() + choose("Fours"))

    assert screen.scores["Fours"] == "16"

def test_fives_score(play):
    screen = play([5, 5, 5, 2, 3], roll() + choose("Fives"))

    assert screen.scores["Fives"] == "15"

def test_sixes_score(play):
    screen = play([6, 6, 6, 6, 1], roll() + choose("Sixes"))

    assert screen.scores["Sixes"] == "24"
