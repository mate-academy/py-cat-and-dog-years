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


@pytest.mark.parametrize(
    "negative_cat_age, negative_dog_age",
    [
        (-1, -1),
        (-24, -24),
        (-28, -29),
        (-17, -35),
    ],
)
def test_negative_animal_age(negative_cat_age: int, negative_dog_age: int) ->  None:
    with pytest.raises(ValueError):
        get_human_age(negative_cat_age, negative_dog_age)


@pytest.mark.parametrize(
    "float_cat_age, float_dog_age",
    [
        (0.5, 0.5),
        (15.75, 45.56),
        (67.67, 69.69),
    ],
)
def test_float_animal_age(float_cat_age: float, float_dog_age: float) -> None:
    with pytest.raises(TypeError):
        get_human_age(float_cat_age, float_dog_age)
