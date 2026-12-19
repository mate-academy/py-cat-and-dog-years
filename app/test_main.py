import pytest
from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age,dog_age, result",
    [
        (0, 0, [0, 0]),
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (27, 27, [2, 2]),
        (28, 28, [3, 2]),
        (100, 100, [21, 17])
    ]
)
def test_example_case(cat_age: int, dog_age: int, result: list) -> None:
    assert get_human_age(cat_age, dog_age) == result


def test_should_raise_exception_when_given_negative() -> None:
    with pytest.raises(ValueError):
        get_human_age(-1, 1)


def test_should_raise_exception_when_given_zero() -> None:
    with pytest.raises(ValueError):
        get_human_age(1, 0)


def test_should_raise_exception_when_given_too_big_value() -> None:
    with pytest.raises(ValueError):
        get_human_age(200, 100)
