import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        ("Hello", 2),
        (3, [4]),
        ({5}, {6: 7})
    ]
)
def test_can_use_only_numeric_values(
        cat_age: int | float,
        dog_age: int | float
) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        (-2, 1),
        (1, -2),
        (-2, -3)
    ]
)
def test_cannot_use_negative_values(
        cat_age: int | float,
        dog_age: int | float
) -> None:
    with pytest.raises(ValueError):
        get_human_age(cat_age, dog_age)


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (0, 0, [0, 0]),
        (14, 0, [0, 0]),
        (14.35, 0, [0, 0]),
        (15, 0, [1, 0]),
        (16, 0, [1, 0]),
        (23, 0, [1, 0]),
        (24, 0, [2, 0]),
        (25, 0, [2, 0]),
        (27, 0, [2, 0]),
        (28, 0, [3, 0]),
        (29, 0, [3, 0]),
        (32, 0, [4, 0]),
        (100, 0, [21, 0])
    ]
)
def test_cat_age(
        cat_age: int | float,
        dog_age: int | float,
        expected: list[int]
) -> None:
    assert (
        get_human_age(cat_age, dog_age) == expected
    )


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (0, 0, [0, 0]),
        (0, 14, [0, 0]),
        (0, 14.35, [0, 0]),
        (0, 15, [0, 1]),
        (0, 16, [0, 1]),
        (0, 23, [0, 1]),
        (0, 24, [0, 2]),
        (0, 25, [0, 2]),
        (0, 29, [0, 3]),
        (0, 30, [0, 3]),
        (0, 34, [0, 4]),
        (0, 104, [0, 18])
    ]
)
def test_dog_age(
        cat_age: int | float,
        dog_age: int | float,
        expected: list[int]
) -> None:
    assert (
        get_human_age(cat_age, dog_age) == expected
    )
