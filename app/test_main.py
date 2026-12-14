from typing import Any

import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age, dog_age, expected_age",
    [
        (0, 0, [0, 0]),
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (27, 27, [2, 2]),
        (28, 28, [3, 2]),
        (29, 29, [3, 3]),
        (100, 100, [21, 17]),
        (-1, 15, [0, 1])
    ],
    ids=[
        "zero_age",
        "less_than_15",
        "1st_human_year",
        "age_before_24",
        "2nd_human_year",
        "age_before_28",
        "different_cat_and_dog_calculation",
        "3rd_dog_human_year",
        "large_age",
        "negative_age"
    ]
)
def test_should_return_correct_age_for_cat_and_dog(
        cat_age: int,
        dog_age: int,
        expected_age: list
) -> None:
    assert get_human_age(cat_age, dog_age) == expected_age


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        ("15", 15),
        (15, [15]),
        (15.5, 15),
        (None, 15),
        (15, True)
    ]
)
def test_raising_type_error_when_age_is_not_int(
        cat_age: Any,
        dog_age: Any
) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)
