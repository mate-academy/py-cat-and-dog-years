from app.main import get_human_age


def test_should_return_zero_for_zero_age() -> None:
    assert get_human_age(0, 0) == [0, 0]


def test_should_return_zero_before_first_human_year() -> None:
    assert get_human_age(14, 14) == [0, 0]


def test_should_return_one_at_fifteen_years() -> None:
    assert get_human_age(15, 15) == [1, 1]


def test_should_return_one_before_second_human_year() -> None:
    assert get_human_age(23, 23) == [1, 1]


def test_should_return_two_at_twenty_four_years() -> None:
    assert get_human_age(24, 24) == [2, 2]


def test_should_return_two_before_next_cat_and_dog_year() -> None:
    assert get_human_age(27, 28) == [2, 2]


def test_should_convert_cat_years_after_twenty_four() -> None:
    assert get_human_age(28, 28) == [3, 2]


def test_should_convert_dog_years_after_twenty_four() -> None:
    assert get_human_age(29, 29) == [3, 3]


def test_should_convert_large_ages() -> None:
    assert get_human_age(100, 100) == [21, 17]
