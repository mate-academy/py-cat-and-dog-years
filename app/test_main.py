from app.main import get_human_age


def test_should_return_zeros_when_inputs_are_zero() -> None:
    assert get_human_age(0, 0) == [0, 0]


def test_should_return_zeroes_when_inputs_under_15() -> None:
    assert get_human_age(14, 14) == [0, 0]


def test_should_return_one_when_ages_are_15() -> None:
    assert get_human_age(15, 15) == [1, 1]


def test_parts_should_return_1_when_ages_below_24() -> None:
    assert get_human_age(23, 23) == [1, 1]


def test_should_return_twos_when_ages_are_24() -> None:
    assert get_human_age(24, 24) == [2, 2]


def test_should_return_two_when_inputs_below_28() -> None:
    assert get_human_age(27, 27) == [2, 2]


def test_should_return_different_amounts_28_and_above() -> None:
    assert get_human_age(28, 28) == [3, 2]


def test_should_have_different_results_for_large_input() -> None:
    assert get_human_age(100, 100) == [21, 17]
