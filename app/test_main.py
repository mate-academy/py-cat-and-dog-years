import pytest
from app.main import get_human_age


@pytest.mark.parametrize("cat_age, dog_age", [
    ("24", 24),
    (24, "24"),
    (None, 24),
    (24, None),
])
def test_invalid_types(cat_age: str | int | None,
                       dog_age: int | str | None) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (0, 0, [0, 0]),
        (-1, 0, [0, 0]),
        (0, -1, [0, 0]),
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (27, 27, [2, 2]),
        (28, 28, [3, 2]),
        (29, 29, [3, 3]),
        (100, 100, [21, 17]),
    ],
)
def test_specific_years(cat_age: int,
                        dog_age: int,
                        expected: list[int]) -> None:
    assert get_human_age(cat_age, dog_age) == expected


def test_cat_over_23() -> None:
    cat_human_age = 1
    for cat_age in range(23, 105, 4):
        assert get_human_age(cat_age, 5) == [cat_human_age, 0]
        cat_human_age += 1


def test_dog_over_23() -> None:
    dog_human_age = 1
    for dog_age in range(23, 105, 5):
        assert get_human_age(5, dog_age) == [0, dog_human_age]
        dog_human_age += 1
