from app.main import get_human_age


def test_should_return_zero_when_age_is_zero() -> None:
    assert get_human_age(0, 0) == [0, 0]


def test_should_return_zero_when_age_less_than_15() -> None:
    assert get_human_age(14, 14) == [0, 0]


def test_should_return_one_when_age_is_15() -> None:
    assert get_human_age(15, 15) == [1, 1]


def test_should_return_one_when_age_less_than_24() -> None:
    assert get_human_age(23, 23) == [1, 1]


def test_should_return_two_when_age_is_24() -> None:
    assert get_human_age(24, 24) == [2, 2]


def test_should_return_two_when_age_less_than_28() -> None:
    assert get_human_age(27, 27) == [2, 2]


def test_should_count_cat_and_dog_differently_after_24() -> None:
    assert get_human_age(28, 28) == [3, 2]


def test_should_convert_big_age_correctly() -> None:
    assert get_human_age(100, 100) == [21, 17]


def test_should_add_one_dog_year_every_5_years_after_24() -> None:
    assert get_human_age(0, 28) == [0, 2]
    assert get_human_age(0, 29) == [0, 3]
