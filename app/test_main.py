import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age,dog_age,human_age",
    [
        (0, 0, [0, 0]),
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (27, 27, [2, 2]),
        (28, 28, [3, 2]),
        (28, 29, [3, 3]),
        (31, 33, [3, 3]),
        (32, 34, [4, 4]),
        (100, 100, [21, 17]),
        (1000, 1000, [246, 197]),
        (-1, -1, [0, 0]),
    ],
    ids=[
        "zero years give 0 human years",
        "14 years are still 0 human years",
        "15 years give 1 human year",
        "23 years are still 1 human year",
        "24 years give 2 human years",
        "27 years are still 2 human years",
        "28 years give 3 cat years but still 2 dog years",
        "29 dog years give 3 human years",
        "31 cat and 33 dog years are still 3 human years",
        "32 cat and 34 dog years give 4 human years",
        "100 years give 21 cat and 17 dog human years",
        "very large ages are converted correctly",
        "negative ages give 0 human years",
    ]
)
def test_should_convert_animal_age_to_human_age(
        cat_age: int,
        dog_age: int,
        human_age: list
) -> None:
    assert get_human_age(cat_age, dog_age) == human_age


@pytest.mark.parametrize(
    "cat_age,dog_age",
    [
        ("15", 15),
        (15, None),
    ],
    ids=[
        "string cat age raises TypeError",
        "None dog age raises TypeError",
    ]
)
def test_should_raise_type_error_for_non_integer_age(
        cat_age: object,
        dog_age: object
) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)
