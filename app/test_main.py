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
            id="age less than 15",
        ),
        pytest.param(
            28,
            24,
            [3, 2],
            id="different ages",
        ),
        pytest.param(
            100,
            100,
            [21, 17],
            id="large ages",
        ),
        pytest.param(
            23,
            23,
            [1, 1],
            id="cat and dog age before 24",
        ),
        pytest.param(
            24,
            24,
            [2, 2],
            id="cat and dog age equals 24",
        ),
        pytest.param(
            27,
            28,
            [2, 2],
            id="cat and dog age before next threshold",
        ),
        pytest.param(
            28,
            0,
            [3, 0],
            id="cat age equals 28",
        ),
        pytest.param(
            0,
            29,
            [0, 3],
            id="dog age equals 29",
        ),
        pytest.param(
            15,
            15,
            [1, 1],
            id="age equals 15",
        )
    ]
)
def test_get_human_age_correctly(
        cat_age: int,
        dog_age: int,
        expected: list[int]
) -> None:
    assert main_module.get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, dog_age, expected_error",
    [
        pytest.param(
            -1,
            -1,
            ValueError,
            id="negative age",
        ),
        pytest.param(
            "1",
            "1",
            TypeError,
            id="invalid input type",
        )
    ]
)
def test_raising_errors_correctly(
        cat_age: int | str,
        dog_age: int | str,
        expected_error: Exception
) -> None:
    with pytest.raises(expected_error):
        main_module.get_human_age(cat_age, dog_age)
