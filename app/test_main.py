import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (-1, -1, [0, 0]),
        (-10, 15, [0, 1]),
        (15, -10, [1, 0]),
        (0, 0, [0, 0]),
        (1, 1, [0, 0]),
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (16, 16, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (25, 25, [2, 2]),
        (27, 27, [2, 2]),
        (28, 28, [3, 2]),
        (29, 29, [3, 3]),
        (31, 33, [3, 3]),
        (32, 33, [4, 3]),
        (31, 34, [3, 4]),
        (32, 34, [4, 4]),
        (100, 100, [21, 17]),
        (0, 100, [0, 17]),
        (100, 0, [21, 0]),
        (15, 24, [1, 2]),
        (24, 15, [2, 1]),
    ],
)
def test_get_human_age(
    cat_age: int,
    dog_age: int,
    expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        ("15", 15),
        (15, "15"),
        (None, 15),
        (15, None),
        ([], 15),
        (15, []),
    ],
)
def test_get_human_age_invalid_types(
    cat_age: object,
    dog_age: object
) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)
