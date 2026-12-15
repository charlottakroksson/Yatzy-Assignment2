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

def test_one_pair_score(play):
    screen = play([3, 3, 2, 4, 5], roll() + choose("One pair"))

    assert screen.scores["One pair"] == "6"

def test_two_pairs_score(play):
    screen = play([2, 2, 5, 5, 6], roll() + choose("Two pairs"))

    assert screen.scores["Two pairs"] == "14"

def test_three_of_a_kind_score(play):
    screen = play([4, 4, 4, 2, 6], roll() + choose("Three of a kind"))

    assert screen.scores["Three of a kind"] == "12"

def test_four_of_a_kind_score(play):
    screen = play([5, 5, 5, 5, 2], roll() + choose("Four of a kind"))

    assert screen.scores["Four of a kind"] == "20"

