from app.main import get_human_age
import pytest


@pytest.mark.parametrize(
    "cat_age, dog_age, result",
    [
        pytest.param(-1, -1, [],
                     id="test should check, "
                     "if the input data has a value below zero"),
        pytest.param(0, 0, [0, 0],
                     id="test should check the age of the male, "
                     "for input value 0 for cat and dog"),
        pytest.param(14, 14, [0, 0],
                     id="test should check the age of the male, "
                     "for input value 14 for cat and dog"),
        pytest.param(15, 15, [1, 1],
                     id="test should check the age of the male, "
                     "for input value 15 for cat and dog"),
        pytest.param(23, 23, [1, 1],
                     id="test should check the age of the male, "
                     "for input value 23 for cat and dog"),
        pytest.param(24, 24, [2, 2],
                     id="test should check the age of the male, "
                     "for input value 24 for cat and dog"),
        pytest.param(27, 27, [2, 2],
                     id="test should check the age of the male, "
                     "for input value 27 for cat and dog"),
        pytest.param(28, 28, [3, 2],
                     id="test should check the age of the male, "
                     "for input value 28 for cat and dog"),
        pytest.param(29, 29, [3, 3],
                     id="test should check the age of the male, "
                     "for input value 29 for cat and dog"),
        pytest.param(100, 100, [21, 17],
                     id="test should check the age of the male, "
                     "for large input values of cat and dog"),
    ]
)
def test_main(cat_age: int, dog_age: int, result: list) -> None:
    assert get_human_age(cat_age, dog_age) == result


def test_should_check_whether_the_length_of_the_output_list_is_correct(
) -> None:
    assert len(get_human_age(14, 14)) == 2


@pytest.mark.parametrize(
    "cat_age, dog_age, expectet_error",
    [
        (23.5, 24.5, TypeError)
    ]
)
def test_get_human_age_raises_error(
    cat_age: float,
    dog_age: float,
    expectet_error: type[Exception]
) -> None:
    with pytest.raises(expectet_error):
        get_human_age(cat_age, dog_age)
