import pytest
import app.main as main_module


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        pytest.param(
            0,
            0,
            [0, 0],
            id="zero age",
        ),
        pytest.param(
            14,
            14,
            [0, 0],
            id="age_less_than_15",
        ),
        pytest.param(
            28,
            24,
            [3, 2],
            id="different_ages",
        ),
        pytest.param(
            100,
            100,
            [21, 17],
            id="large_ages",
        ),
        pytest.param(
            23,
            23,
            [1, 1],
            id="cat_and_dog_age_before_24",
        ),
        pytest.param(
            24,
            24,
            [2, 2],
            id="cat_and_dog_age_equals_24",
        ),
        pytest.param(
            27,
            28,
            [2, 2],
            id="cat_and_dog_age_before_next_threshold",
        ),
        pytest.param(
            28,
            0,
            [3, 0],
            id="cat_age_equals_28",
        ),
        pytest.param(
            0,
            29,
            [0, 3],
            id="dog_age_equals_29",
        ),
        pytest.param(
            15,
            15,
            [1, 1],
            id="age_equals_15",
        )
    ]
)
def test_get_human_age_correctly(
        cat_age: int,
        dog_age: int,
        expected: list[int]
) -> None:
    assert main_module.get_human_age(cat_age, dog_age) == expected
