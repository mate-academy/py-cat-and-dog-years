from app.main import get_human_age


def test_get_human_age() -> None:
    assert get_human_age(15, 15) == [1, 1]


def test_get_human_age_if_ages_0() -> None:
    assert get_human_age(0, 0) == [0, 0]


def test_get_human_age_if_human_age_less_then_1() -> None:
    assert get_human_age(14, 14) == [0, 0]


def test_get_human_age_with_different_ages() -> None:
    assert get_human_age(28, 23) == [3, 1]


def test_get_human_age_with_different_ages_but_same_human_age() -> None:
    assert get_human_age(27, 28) == [2, 2]
