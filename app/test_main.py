import pytest

from app import main


@pytest.mark.parametrize(
    "cat_age,dog_age,expected",
    [
        (0, 0, [0, 0]),
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (27, 28, [2, 2]),
        (28, 29, [3, 3]),
        (100, 100, [21, 17]),
        (-1, -1, [0, 0]),
    ],
    ids=[
        "zero ages give zero human years",
        "just below the first threshold",
        "first threshold gives 1 human year",
        "just below the second threshold",
        "second threshold gives 2 human years",
        "just below the next extra year",
        "next extra year: every 4 for cat, 5 for dog",
        "large ages",
        "negative ages give zero human years",
    ]
)
def test_get_human_age(cat_age: int, dog_age: int, expected: list) -> None:
    assert main.get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age,dog_age",
    [
        ("15", 15),
        (15, "15"),
        (None, 15),
        (15, None),
    ],
    ids=[
        "string cat age",
        "string dog age",
        "missing cat age",
        "missing dog age",
    ]
)
def test_get_human_age_rejects_wrong_types(
    cat_age: object,
    dog_age: object
) -> None:
    with pytest.raises(TypeError):
        main.get_human_age(cat_age, dog_age)
