from app.main import get_human_age
import pytest


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (0, 0, [0, 0]),
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (27, 27, [2, 2]),
        (28, 28, [3, 2]),
        (28, 29, [3, 3]),
        (31, 31, [3, 3]),
        (32, 32, [4, 3]),
        (33, 33, [4, 3]),
        (32, 34, [4, 4]),
        (35, 35, [4, 4]),
        (36, 36, [5, 4]),
        (38, 38, [5, 4]),
        (36, 39, [5, 5]),
        (100, 100, [21, 17]),
        (1000000, 1000000, [249996, 199997]),
        (-5, -5, [0, 0]),
    ],
)
def test_should_convert_pet_years_to_human_years(cat_age: int,
                                                 dog_age: int,
                                                 expected: list) -> None:
    assert get_human_age(cat_age, dog_age) == expected


def test_should_raise_type_error_when_cat_age_passed_a_string() -> None:
    with pytest.raises(TypeError):
        get_human_age("10", 10)


def test_should_raise_type_error_when_dog_age_passed_a_string() -> None:
    with pytest.raises(TypeError):
        get_human_age(10, "10")
