from typing import Union
import pytest
from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age,dog_age,expected",
    [
        # Negative and zero values
        (-1, -1, [0, 0]),
        (0, 0, [0, 0]),
        # Boundary: 14 -> 0, 15 -> 1
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        # Boundary: 23 -> 1, 24 -> 2
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        # Boundary: 27/28 -> 2
        (27, 28, [2, 2]),
        # Boundary: 28/29 -> 3
        (28, 29, [3, 3]),
        # Large numbers
        (100, 100, [21, 17]),
    ],
)
def test_get_human_age(cat_age: int, dog_age: int, expected: list) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age,dog_age",
    [
        ("15", 15),
        (15, "15"),
        (None, 15),
        (15, None),
        (15.5, 15),
        (15, 15.5),
        ([15], 15),
        (15, [15]),
    ],
)
def test_get_human_age_invalid_types(
    cat_age: Union[int, str, None, list],
    dog_age: Union[int, str, None, list]
) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)
