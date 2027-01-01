from app.main import get_human_age


def test_should_return_zero_for_zero_age() -> None:
    assert get_human_age(0, 0) == [0, 0]


def test_should_return_zero_for_ages_less_than_15() -> None:
    assert get_human_age(14, 14) == [0, 0]


def test_should_return_one_for_15_years() -> None:
    assert get_human_age(15, 15) == [1, 1]


def test_should_return_one_for_23_years() -> None:
    assert get_human_age(23, 23) == [1, 1]


def test_should_return_two_for_24_years() -> None:
    assert get_human_age(24, 24) == [2, 2]


def test_should_return_two_for_27_years() -> None:
    assert get_human_age(27, 27) == [2, 2]


def test_should_return_different_ages_for_cat_and_dog() -> None:
    assert get_human_age(28, 28) == [3, 2]


def test_should_convert_100_years() -> None:
    assert get_human_age(100, 100) == [21, 17]
