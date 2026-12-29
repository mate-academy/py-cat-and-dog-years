import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age,dog_age,expected",
    [
        pytest.param(-1, -1, [0, 0], id="negative ages give 0"),
        pytest.param(0, 0, [0, 0], id="zero ages give 0"),
        pytest.param(14, 14, [0, 0], id="last year before the 1st human year"),
        pytest.param(15, 15, [1, 1], id="1st human year starts at 15"),
        pytest.param(23, 23, [1, 1], id="last year before the 2nd human year"),
        pytest.param(24, 24, [2, 2], id="2nd human year starts at 24"),
        pytest.param(27, 28, [2, 2], id="last year before the 3rd human year"),
        pytest.param(28, 29, [3, 3], id="3rd human year: cat 28, dog 29"),
        pytest.param(100, 100, [21, 17], id="large ages"),
        pytest.param(24, 0, [2, 0], id="cat and dog are independent"),
    ],
)
def test_get_human_age(
        cat_age: int,
        dog_age: int,
        expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age,dog_age",
    [
        pytest.param("15", 15, id="cat age is a string"),
        pytest.param(15, None, id="dog age is None"),
    ],
)
def test_get_human_age_raises_type_error(
        cat_age: object,
        dog_age: object
) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)
