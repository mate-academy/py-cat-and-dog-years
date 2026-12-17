import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age ,dog_age, expected",
    [
        (0, 0, [0, 0]),
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (27, 27, [2, 2]),
        (28, 28, [3, 2]),
        (28, 29, [3, 3]),
        (28, 10, [3, 0]),
        (10, 29, [0, 3]),
        (100, 100, [21, 17]),
        (31, 33, [3, 3]),
        (32, 34, [4, 4])
    ]
)
def test_get_human_age_valid_cases(
        cat_age: int,
        dog_age: int,
        expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, dog_age, error",
    [
        (-1, 0, ValueError),
        (0, -5, ValueError),
        ("15", 10, TypeError),
        (10, None, TypeError)
    ]
)
def test_get_human_age_invalid_input(
        cat_age: int,
        dog_age: int,
        error: type[Exception]
) -> None:
    with pytest.raises(error):
        get_human_age(cat_age, dog_age)
