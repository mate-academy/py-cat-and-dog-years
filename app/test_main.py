import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        ("Hello", 2),
        (3, [4]),
        ({5}, {6: 7}),
        ((8), True),
        (9.5, 9.9)
    ]
)
def test_can_use_only_int_values(
        cat_age: int,
        dog_age: int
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
        cat_age: int,
        dog_age: int
) -> None:
    with pytest.raises(ValueError):
        get_human_age(cat_age, dog_age)


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (0, 0, [0, 0])
    ]
)
def test_zero_values(
        cat_age: int,
        dog_age: int,
        expected: list[int]
) -> None:
    assert (
        get_human_age(cat_age, dog_age) == expected
    )


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (14, 0, [0, 0]),
        (15, 0, [1, 0]),
        (16, 0, [1, 0]),
        (23, 0, [1, 0]),
        (24, 0, [2, 0]),
        (25, 0, [2, 0]),
        (27, 0, [2, 0]),
        (28, 0, [3, 0]),
        (29, 0, [3, 0]),
        (31, 0, [3, 0]),
        (32, 0, [4, 0]),
        (33, 0, [4, 0]),
        (99, 0, [20, 0]),
        (100, 0, [21, 0]),
        (101, 0, [21, 0])
    ]
)
def test_cat_age(
        cat_age: int,
        dog_age: int,
        expected: list[int]
) -> None:
    assert (
        get_human_age(cat_age, dog_age) == expected
    )


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (0, 14, [0, 0]),
        (0, 15, [0, 1]),
        (0, 16, [0, 1]),
        (0, 23, [0, 1]),
        (0, 24, [0, 2]),
        (0, 25, [0, 2]),
        (0, 28, [0, 2]),
        (0, 29, [0, 3]),
        (0, 30, [0, 3]),
        (0, 33, [0, 3]),
        (0, 34, [0, 4]),
        (0, 35, [0, 4]),
        (0, 103, [0, 17]),
        (0, 104, [0, 18]),
        (0, 105, [0, 18])
    ]
)
def test_dog_age(
        cat_age: int,
        dog_age: int,
        expected: list[int]
) -> None:
    assert (
        get_human_age(cat_age, dog_age) == expected
    )
