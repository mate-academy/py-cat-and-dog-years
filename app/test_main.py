import pytest


from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (15, 15, [1, 1]),
        (14, 14, [0, 0]),
        (24, 24 , [2, 2]),
        (23, 23, [1, 1]),
        (27, 27, [2, 2]),
        (28, 28, [3, 2]),
        (100, 100, [21, 17]),
        (0, 0, [0, 0]),
        (0, 28, [0, 2]),
        (0, 29, [0, 3])
    ],
)
def test_animal_age_in_human_age(
        cat_age: int,
        dog_age: int,
        expected: list[int],
) -> None:
    assert get_human_age(cat_age, dog_age) == expected
