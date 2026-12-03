from app.main import get_human_age


def test_should_return_zeros_when_ages_are_zero() -> None:
    assert get_human_age(0, 0) == [0, 0]


def test_should_return_zeros_when_ages_less_than_fifteen() -> None:
    assert get_human_age(14, 14) == [0, 0]


def test_should_return_one_when_ages_are_fifteen() -> None:
    assert get_human_age(15, 15) == [1, 1]


def test_should_return_one_before_twenty_four() -> None:
    assert get_human_age(23, 23) == [1, 1]


def test_should_return_two_when_ages_are_twenty_four() -> None:
    assert get_human_age(24, 24) == [2, 2]


def test_should_return_two_when_ages_before_next_steps() -> None:
    assert get_human_age(27, 27) == [2, 2]
    assert get_human_age(28, 28) == [3, 2]


def test_should_convert_ages_greater_than_twenty_four() -> None:
    assert get_human_age(28, 29) == [3, 3]
    assert get_human_age(100, 100) == [21, 17]
