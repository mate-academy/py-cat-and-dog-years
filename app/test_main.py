import pytest
from app import main


@pytest.mark.parametrize(
    "cat_age,dog_age,result",
    [
        (0, 0, [0, 0]),
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (27, 27, [2, 2]),
        (28, 28, [3, 2]),
        (28, 29, [3, 3]),
        (100, 100, [21, 17]),
    ]
)
def test_different_value(cat_age: int, dog_age: int, result: list) -> None:
    assert main.get_human_age(cat_age, dog_age) == result


@pytest.mark.parametrize(
    "cat_age,dog_age",
    [
        (-1, 0),
        (0, -1)
    ]
)
def test_negative_value(cat_age: int, dog_age: int) -> None:
    with pytest.raises(ValueError):
        main.get_human_age(cat_age, dog_age)


@pytest.mark.parametrize(
    "cat_age,dog_age",
    [
        ("1", 1),
        (1, "1")
    ]
)
def test_invalid_type_input(cat_age: object, dog_age: object) -> None:
    with pytest.raises(TypeError):
        main.get_human_age(cat_age, dog_age)
