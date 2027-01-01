from typing import Any

import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    ("cat_age", "dog_age", "expected"),
    [
        pytest.param(15, 15, [1, 1], id="default_check"),
        pytest.param(0, 0, [0, 0], id="check_zero_age"),
        pytest.param(-1, -1, [0, 0], id="negative_ages"),
        pytest.param(14, 14, [0, 0], id="low_limit"),
        pytest.param(23, 23, [1, 1], id="below_24"),
        pytest.param(24, 24, [2, 2], id="at_24"),
        pytest.param(27, 28, [2, 2], id="cat_27_dog_28"),
        pytest.param(28, 28, [3, 2], id="cat_28_dog_28"),
        pytest.param(29, 29, [3, 3], id="dog_step_at_29"),
        pytest.param(29, 30, [3, 3], id="dog_30"),
        pytest.param(100, 100, [21, 17], id="large_ages"),
        pytest.param(10_000, 10_000, [2496, 1997], id="very_large_ages"),
    ],
)
def test_get_human_age(
        cat_age: int,
        dog_age: int,
        expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    ("cat_age", "dog_age"),
    [
        pytest.param("15", 15, id="invalid_type"),
        pytest.param(None, 10, id="none_type"),
    ],
)
def test_get_human_age_invalid_inputs(cat_age: Any, dog_age: Any) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)
