from app.main import get_human_age


def test_zero_ages_return_zero_human_years() -> None:
    assert get_human_age(0, 0) == [0, 0]


def test_ages_below_first_threshold_return_zero() -> None:
    assert get_human_age(14, 14) == [0, 0]


def test_exactly_first_threshold_gives_one_human_year() -> None:
    assert get_human_age(15, 15) == [1, 1]


def test_ages_within_second_interval_give_one_human_year() -> None:
    assert get_human_age(23, 23) == [1, 1]


def test_exactly_second_threshold_gives_two_human_years() -> None:
    assert get_human_age(24, 24) == [2, 2]


def test_ages_just_below_third_threshold_cat_and_dog() -> None:
    assert get_human_age(27, 27) == [2, 2]


def test_third_threshold_differs_for_cat_and_dog() -> None:
    # cat: every 4 years after 24 → 28 gives +1
    # dog: every 5 years after 24 → 28 gives no extra
    assert get_human_age(28, 28) == [3, 2]


def test_large_ages_convert_correctly() -> None:
    assert get_human_age(100, 100) == [21, 17]


def test_cat_and_dog_ages_are_independent() -> None:
    assert get_human_age(28, 0) == [3, 0]
    assert get_human_age(0, 28) == [0, 2]
    assert get_human_age(24, 29) == [2, 3]
    assert get_human_age(29, 24) == [3, 2]


def test_result_is_a_list_of_two_ints() -> None:
    result = get_human_age(100, 100)
    assert isinstance(result, list)
    assert len(result) == 2
    assert isinstance(result[0], int)
    assert isinstance(result[1], int)


def test_returns_whole_years_discarding_remainder() -> None:
    assert get_human_age(30, 30) == [3, 3]
    assert get_human_age(31, 31) == [3, 3]
    assert get_human_age(35, 35) == [4, 4]
