import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age,dog_age,expected",
    [
        (0, 0, [0, 0]),
        (-1, -1, [0, 0]),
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
        (31, 31, [3, 3]),
        (32, 32, [4, 3]),
        (33, 33, [4, 3]),
        (34, 34, [4, 4]),
        (15, 14, [1, 0]),
        (14, 15, [0, 1]),
        (100, 0, [21, 0]),
        (0, 100, [0, 17]),
        (-5, 29, [0, 3]),
        (28, -5, [3, 0]),
        (100, 100, [21, 17]),
        (1000, 1001, [246, 197]),
    ],
)
def test_get_human_age(
    cat_age: int, dog_age: int, expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age,dog_age",
    [
        ("15", 15),
        (15, "15"),
        (None, 15),
        (15, None),
    ],
)
def test_get_human_age_invalid_type(
    cat_age: int | str | None, dog_age: int | str | None
) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)
