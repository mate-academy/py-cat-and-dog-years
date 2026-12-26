import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (28, 0, [3, 0]),
        (0, 29, [0, 3]),
        (100, 0, [21, 0]),
        (0, 100, [0, 17]),
        (31, 0, [3, 0]),
        (0, 33, [0, 3]),
    ],
    ids=[
        "less_than_15_years_are_0_human_years",
        "first_15_years_are_1_human_year",
        "more_than_15_and_less_than_24_years_are_1_human_year",
        "next_9_years_are_2_human_years",
        "28_years_of_cat_are_3_human_years",
        "29_years_of_dog_are_3_human_years",
        "100_years_of_cat_are_21_human_years",
        "100_years_of_dog_are_17_human_years",
        "less_than_32_years_of_cat_are_3_human_years",
        "less_than_34_years_of_dog_are_3_human_years",
    ],
)
def test_get_human_age(
    cat_age: int,
    dog_age: int,
    expected: list[int],
) -> None:
    assert get_human_age(cat_age, dog_age) == expected
