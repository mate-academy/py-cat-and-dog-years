import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age,dog_age,human_ages",
    [
        pytest.param(-1, -1, [0, 0], id="negative ages give 0 human years"),
        pytest.param(0, 0, [0, 0], id="zero ages give 0 human years"),
        pytest.param(14, 14, [0, 0], id="14 years are not enough for 1"),
        pytest.param(15, 15, [1, 1], id="first 15 years give 1"),
        pytest.param(23, 23, [1, 1], id="23 years are not enough for 2"),
        pytest.param(24, 24, [2, 2], id="next 9 years give 1 more"),
        pytest.param(27, 27, [2, 2], id="27 years are not enough for 3"),
        pytest.param(27, 28, [2, 2], id="remainder should be discarded"),
        pytest.param(28, 29, [3, 3], id="4 cat and 5 dog years give 1 more"),
        pytest.param(28, 28, [3, 2], id="cat and dog rules are different"),
        pytest.param(100, 100, [21, 17], id="large ages"),
    ]
)
def test_should_convert_ages_to_human_years(
        cat_age: int,
        dog_age: int,
        human_ages: list
) -> None:
    assert get_human_age(cat_age, dog_age) == human_ages


@pytest.mark.parametrize(
    "cat_age,dog_age",
    [
        pytest.param("15", 15, id="cat age is a string"),
        pytest.param(15, None, id="dog age is None"),
    ]
)
def test_should_raise_type_error_when_age_is_not_a_number(
        cat_age: int,
        dog_age: int
) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)
