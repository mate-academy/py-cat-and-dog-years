import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age,dog_age,expected",
    [
        (0, 0, [0, 0]),
        (-1, -5, [0, 0]),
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
    ],
)
def test_should_convert_cat_and_dog_ages_correctly(
    cat_age: int,
    dog_age: int,
    expected: list[int],
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "invalid_cat_age,invalid_dog_age",
    [
        ("15", 10),
        (10, "20"),
        (None, 5),
        (5, None),
        (12.5, 10),
        (True, 10),
    ],
)
def test_should_raise_type_error_for_invalid_types(
    invalid_cat_age: object,
    invalid_dog_age: object,
) -> None:
    with pytest.raises(TypeError):
        get_human_age(invalid_cat_age, invalid_dog_age)
