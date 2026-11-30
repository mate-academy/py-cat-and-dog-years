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
        (29, 29, [3, 3]),
        (100, 100, [21, 17]),
    ],
    ids=[
        "zero years should convert into 0 human years",
        "14 years should still convert into 0 human years",
        "15 years should convert into 1 human year",
        "23 years should still convert into 1 human year",
        "24 years should convert into 2 human years",
        "27 years should still convert into 2 human years",
        "28 years: cat gets 3 human years, dog still 2",
        "29 years: dog gets 3 human years",
        "100 years should convert into 21 and 17 human years",
    ],
)
def test_should_convert_animal_age_into_human_age(
        cat_age: int,
        dog_age: int,
        human_age: list
) -> None:
    assert get_human_age(cat_age, dog_age) == human_age


def test_should_return_zero_for_negative_age() -> None:
    assert get_human_age(-1, -1) == [0, 0]


def test_should_handle_very_large_age() -> None:
    assert get_human_age(1000, 1000) == [246, 197]


@pytest.mark.parametrize(
    "cat_age,dog_age",
    [
        ("15", 15),
        (15, None),
    ],
    ids=[
        "string cat age should raise TypeError",
        "None dog age should raise TypeError",
    ],
)
def test_should_raise_type_error_for_incorrect_type(
        cat_age: object,
        dog_age: object
) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)
