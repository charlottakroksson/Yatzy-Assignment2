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


def test_small_straight_score(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Small straight"))

    assert screen.scores["Small straight"] == "15"


def test_large_straight_score(play):
    screen = play([2, 3, 4, 5, 6], roll() + choose("Large straight"))

    assert screen.scores["Large straight"] == "20"


def test_full_house_score(play):
    screen = play([3, 3, 3, 5, 5], roll() + choose("Full house"))

    assert screen.scores["Full house"] == "19"


def test_chance_score(play):
    screen = play([1, 2, 3, 4, 6], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "16"


def test_upper_section_bonus_at_63(play):
    screen = play(
        [
            1,
            1,
            1,
            2,
            3,
            2,
            2,
            2,
            1,
            3,
            3,
            3,
            3,
            1,
            2,
            4,
            4,
            4,
            1,
            2,
            5,
            5,
            5,
            1,
            2,
            6,
            6,
            6,
            1,
            2,
        ],
        roll()
        + choose("Ones")
        + roll()
        + choose("Twos")
        + roll()
        + choose("Threes")
        + roll()
        + choose("Fours")
        + roll()
        + choose("Fives")
        + roll()
        + choose("Sixes"),
    )

    assert screen.scores["Sum"] == "63"

    # Current behaviour: no bonus is given when the upper sum is exactly 63.
    assert screen.scores["Bonus"] == ""
    assert screen.scores["Total"] == "63"


def test_upper_section_bonus_at_64(play):
    screen = play(
        [
            1,
            1,
            1,
            1,
            3,
            2,
            2,
            2,
            1,
            3,
            3,
            3,
            3,
            1,
            2,
            4,
            4,
            4,
            1,
            2,
            5,
            5,
            5,
            1,
            2,
            6,
            6,
            6,
            1,
            2,
        ],
        roll()
        + choose("Ones")
        + roll()
        + choose("Twos")
        + roll()
        + choose("Threes")
        + roll()
        + choose("Fours")
        + roll()
        + choose("Fives")
        + roll()
        + choose("Sixes"),
    )

    assert screen.scores["Sum"] == "64"
    assert screen.scores["Bonus"] == "50"
    assert screen.scores["Total"] == "114"


def test_yatzy_score(play):
    screen = play([5, 5, 5, 5, 5], roll() + choose("Yatzy"))

    assert screen.scores["Yatzy"] == "50"


def test_complete_game_reaches_end_screen(play):
    screen = play(
        [1, 2, 3, 4, 5] * 15,
        roll()
        + choose("Ones")
        + roll()
        + choose("Twos")
        + roll()
        + choose("Threes")
        + roll()
        + choose("Fours")
        + roll()
        + choose("Fives")
        + roll()
        + choose("Sixes")
        + roll()
        + choose("One pair")
        + roll()
        + choose("Two pairs")
        + roll()
        + choose("Three of a kind")
        + roll()
        + choose("Four of a kind")
        + roll()
        + choose("Small straight")
        + roll()
        + choose("Large straight")
        + roll()
        + choose("Full house")
        + roll()
        + choose("Chance")
        + roll()
        + choose("Yatzy"),
    )

    assert screen.final == "45"
    assert screen.details == "Upper section: 15   Bonus: no"
    assert screen.verdict == "Better luck next time."
