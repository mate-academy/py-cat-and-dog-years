from typing import Any

import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age,dog_age,expected_human_age",
    [
        pytest.param(-1, -1, [0, 0], id="negative_ages_should_return_zeros"),
        pytest.param(0, 0, [0, 0], id="zero_ages_should_return_zeros"),
        pytest.param(14, 14, [0, 0], id="before_first_human_year_threshold"),
        pytest.param(15, 15, [1, 1], id="exact_first_human_year_threshold"),
        pytest.param(23, 23, [1, 1], id="before_second_human_year_threshold"),
        pytest.param(24, 24, [2, 2], id="exact_second_human_year_threshold"),
        pytest.param(27, 27, [2, 2], id="before_third_cat_human_year"),
        pytest.param(28, 28, [3, 2], id="cat_reaches_3_dog_stays_2"),
        pytest.param(28, 29, [3, 3], id="dog_reaches_3_human_years"),
        pytest.param(100, 100, [21, 17], id="large_ages_conversion"),
    ],
)
def test_get_human_age(
    cat_age: int,
    dog_age: int,
    expected_human_age: list[int],
) -> None:
    assert get_human_age(cat_age, dog_age) == expected_human_age


@pytest.mark.parametrize(
    "cat_age,dog_age",
    [
        pytest.param("15", 15, id="cat_age_as_string"),
        pytest.param(15, "15", id="dog_age_as_string"),
        pytest.param(None, 15, id="cat_age_as_none"),
        pytest.param(15, [15], id="dog_age_as_list"),
    ],
)
def test_get_human_age_invalid_types(cat_age: Any, dog_age: Any) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)
