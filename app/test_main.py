import pytest
from typing import Any
from app import main


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (0, 0, [0, 0]),
        (14, 0, [0, 0]),
        (15, 0, [1, 0]),
        (23, 0, [1, 0]),
        (24, 0, [2, 0]),
        (27, 0, [2, 0]),
        (28, 0, [3, 0]),
        (31, 0, [3, 0]),
        (32, 0, [4, 0]),
        (0, 14, [0, 0]),
        (0, 15, [0, 1]),
        (0, 23, [0, 1]),
        (0, 24, [0, 2]),
        (0, 28, [0, 2]),
        (0, 29, [0, 3]),
        (0, 33, [0, 3]),
        (0, 34, [0, 4]),
        (100, 100, [21, 17]),
    ],
)
def test_get_human_age(
        cat_age: int, dog_age: int, expected: list[int]
) -> None:
    assert main.get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        (-15, -15),
        (-1, -1),
    ],
)
def test_get_dog_age(cat_age: int, dog_age: int) -> None:
    with pytest.raises(ValueError):
        main.get_human_age(cat_age, dog_age)


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        ("15", 15),
        (15, None),
        (True, 15),
        (15, False),
    ],
)
def test_get_human_age_rejects_invalid_types(
        cat_age: Any, dog_age: Any
) -> None:
    with pytest.raises(TypeError):
        main.get_human_age(cat_age, dog_age)


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        (-1, 0),
        (0, -1)
    ],
)
def test_get_human_age_rejects_negative_ages(
    cat_age: int, dog_age: int
) -> None:
    with pytest.raises(ValueError):
        main.get_human_age(cat_age, dog_age)
