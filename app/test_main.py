import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (0, 0, [0, 0]),
        (-1, -5, [0, 0]),
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (27, 27, [2, 2]),
        (28, 28, [3, 2]),
        (100, 100, [21, 17]),
        (27, 0, [2, 0]),
        (28, 0, [3, 0]),
        (0, 28, [0, 2]),
        (0, 29, [0, 3]),
        (31, 0, [3, 0]),
        (32, 0, [4, 0]),
        (0, 33, [0, 3]),
        (0, 34, [0, 4]),
        (100, 0, [21, 0]),
        (0, 100, [0, 17]),
    ],
    ids=[
        "zero_ages_are_0_human_years",
        "negative_ages_are_0_human_years",
        "less_than_15_years_are_0_human_years",
        "first_15_years_are_1_human_year",
        "23_years_stay_1_human_year",
        "24_years_are_2_human_years",
        "27_and_27_years_are_2_and_2_human_years",
        "28_and_28_years_are_3_and_2_human_years",
        "100_and_100_years_are_21_and_17_human_years",
        "27_cat_years_are_2_human_years",
        "28_cat_years_are_3_human_years",
        "28_dog_years_are_2_human_years",
        "29_dog_years_are_3_human_years",
        "31_cat_years_are_3_human_years",
        "32_cat_years_are_4_human_years",
        "33_dog_years_are_3_human_years",
        "34_dog_years_are_4_human_years",
        "100_cat_years_are_21_human_years",
        "100_dog_years_are_17_human_years",
    ],
)
def test_get_human_age(
    cat_age: int,
    dog_age: int,
    expected: list[int],
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        ("15", 15),
        (15, "15"),
        (None, 15),
        (15, None),
    ],
    ids=[
        "cat_age_as_string_raises_type_error",
        "dog_age_as_string_raises_type_error",
        "cat_age_as_none_raises_type_error",
        "dog_age_as_none_raises_type_error",
    ],
)
def test_get_human_age_rejects_incorrect_types(
    cat_age: int | str | None,
    dog_age: int | str | None,
) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)
