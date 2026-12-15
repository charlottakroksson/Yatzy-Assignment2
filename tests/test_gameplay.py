from helper import roll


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
