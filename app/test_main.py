import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (0, 0, [0, 0]),
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (27, 27, [2, 2]),
        (28, 28, [3, 2]),
        (100, 100, [21, 17]),
    ],
)
def test_get_human_age_examples_and_boundaries(
    cat_age: int, dog_age: int, expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (28, 0, [3, 0]),
        (0, 28, [0, 2]),
        (24, 29, [2, 3]),
        (29, 24, [3, 2]),
        (30, 30, [3, 3]),
        (31, 31, [3, 3]),
        (35, 35, [4, 4]),
    ],
)
def test_cat_and_dog_ages_are_independent_and_discard_remainder(
    cat_age: int, dog_age: int, expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        # Cat threshold at 28: 27 → 2, 28 → 3
        (27, 0, [2, 0]),
        (28, 0, [3, 0]),
        # Cat threshold at 32: 31 → 3, 32 → 4
        (31, 0, [3, 0]),
        (32, 0, [4, 0]),
        # Dog threshold at 29: 28 → 2, 29 → 3
        (0, 28, [0, 2]),
        (0, 29, [0, 3]),
        # Dog threshold at 34: 33 → 3, 34 → 4
        (0, 33, [0, 3]),
        (0, 34, [0, 4]),
    ],
)
def test_thresholds_change_conversion_at_exact_age(
    cat_age: int, dog_age: int, expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


def test_result_is_a_list_of_two_ints() -> None:
    result = get_human_age(28, 28)
    assert isinstance(result, list)
    assert len(result) == 2
    assert isinstance(result[0], int)
    assert isinstance(result[1], int)


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        (-1, 0),
        (0, -1),
        (-1, -1),
    ],
)
def test_negative_age_raises_value_error(cat_age: int, dog_age: int) -> None:
    with pytest.raises(ValueError):
        get_human_age(cat_age, dog_age)


@pytest.mark.parametrize(
    "cat_age, dog_age, expected_exception",
    [
        ("15", 15, TypeError),
        (15, "15", TypeError),
        (None, 15, TypeError),
        (15, None, TypeError),
        (15.0, 15, TypeError),
        (15, 15.0, TypeError),
        (True, 15, TypeError),
        (15, False, TypeError),
    ],
)
def test_incorrect_input_type_raises_type_error(
    cat_age: object, dog_age: object, expected_exception: type[Exception]
) -> None:
    with pytest.raises(expected_exception):
        get_human_age(cat_age, dog_age)  # type: ignore[arg-type]
