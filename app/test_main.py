import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        pytest.param(0, 0, [0, 0], id="zeros"),
        pytest.param(14, 14, [0, 0], id="under_15"),
        pytest.param(15, 15, [1, 1], id="exactly_15"),
        pytest.param(23, 23, [1, 1], id="below_24"),
        pytest.param(24, 24, [2, 2], id="exactly_24"),
        pytest.param(27, 27, [2, 2], id="below_28"),
        pytest.param(28, 28, [3, 2], id="28_cat_changes_dog_does_not"),
        pytest.param(31, 28, [3, 2], id="cat_before_32_dog_before_29"),
        pytest.param(32, 28, [4, 2], id="cat_changes_at_32_dog_unchanged"),
        pytest.param(32, 32, [4, 3], id="32_both_differ"),
        pytest.param(15, 24, [1, 2], id="different_ages_per_animal"),
        pytest.param(15, 28, [1, 2], id="dog_before_transition"),
        pytest.param(15, 29, [1, 3], id="dog_transition_year"),
        pytest.param(100, 100, [21, 17], id="large_input"),
        pytest.param(1000, 1000, [246, 197], id="very_large_input"),
    ],
)
def test_get_human_age(
    cat_age: int,
    dog_age: int,
    expected: list[int],
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        pytest.param(-1, 5, id="negative_cat"),
        pytest.param(5, -1, id="negative_dog"),
        pytest.param(-1, -1, id="both_negative"),
    ],
)
def test_should_raise_value_error_when_age_is_negative(
    cat_age: int,
    dog_age: int,
) -> None:
    with pytest.raises(ValueError):
        get_human_age(cat_age, dog_age)


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        pytest.param("5", 5, id="string_cat"),
        pytest.param(5, "5", id="string_dog"),
        pytest.param(5.5, 5, id="float_cat"),
        pytest.param(5, None, id="none_dog"),
        pytest.param([5], 5, id="list_cat"),
    ],
)
def test_should_raise_type_error_when_age_is_not_integer(
    cat_age: object,
    dog_age: object,
) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)
