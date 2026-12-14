import pytest

from app.main import get_human_age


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
        (29, 29, [3, 3]),
        (100, 100, [21, 17]),
        (15, 100, [1, 17]),
        (100, 15, [21, 1]),
        (-3, 15, [0, 1]),
        (-12, -42, [0, 0]),
        (1000, 1000, [246, 197]),
        (14, 15, [0, 1]),
    ],
)
def test_get_human_age_converter(
    cat_age: int,
    dog_age: int,
    result: list[int],
) -> None:
    assert get_human_age(cat_age, dog_age) == result


@pytest.mark.parametrize(
    "cat_age,dog_age,exception",
    [
        (True, 10, TypeError),
        (10, False, TypeError),
        ("10", 10, TypeError),
        (10, None, TypeError),
        ([10], 10, TypeError),
    ],
)
def test_get_human_age_converter_exception(
    cat_age: int,
    dog_age: int,
    exception: type[Exception],
) -> None:
    with pytest.raises(exception):
        get_human_age(cat_age, dog_age)
