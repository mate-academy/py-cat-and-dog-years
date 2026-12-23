import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age,dog_age,expected",
    [
        (0, 0, [0, 0]),
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (27, 27, [2, 2]),
        (28, 28, [3, 2]),
        (100, 100, [21, 17]),
    ],
)
def test_get_human_age_examples(
    cat_age: int,
    dog_age: int,
    expected: list
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age,dog_age,expected",
    [
        (28, 29, [3, 2]),
        (32, 34, [4, 3]),
        (36, 39, [5, 4]),
        (40, 44, [6, 5]),
    ],
)
def test_get_human_age_additional_boundaries(
    cat_age: int,
    dog_age: int,
    expected: list
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


def test_get_human_age_different_ages() -> None:
    assert get_human_age(15, 24) == [1, 2]
    assert get_human_age(24, 28) == [2, 2]
    assert get_human_age(100, 15) == [21, 1]
    assert get_human_age(15, 100) == [1, 17]
