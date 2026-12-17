from typing import Any

import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age, dog_age, extended",
    [
        (0, 0, [0, 0]),
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (27, 27, [2, 2]),
        (28, 28, [3, 2]),
        (31, 28, [3, 2]),
        (32, 29, [4, 3]),
        (35, 33, [4, 3]),
        (36, 34, [5, 4]),
        (100, 100, [21, 17]),
    ],
)
def test_get_human_age(
    cat_age: int,
    dog_age: int,
    extended: list,
) -> None:
    assert get_human_age(cat_age, dog_age) == extended


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        ("a", 8),
        (2, "a"),
        (None, 2),
        (2, None),
        ("a", "a"),
        (None, None),
        (3.3, 3.3),
        (3.3, 3),
        (3, 3.3),
    ],
)
def test_should_raise_error_if_cat_age_or_dog_age_is_not_integer_or_none(
    cat_age: Any,
    dog_age: Any,
) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        (-1, 2),
        (2, -1),
        (-1, -1),
    ],
)
def test_should_raise_error_if_cat_age_or_dog_age_is_negative(
    cat_age: int,
    dog_age: int,
) -> None:
    with pytest.raises(ValueError):
        get_human_age(cat_age, dog_age)
