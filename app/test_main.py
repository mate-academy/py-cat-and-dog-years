import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (0, 0, [0, 0]),
        (14, 14, [0, 0]),
        (15, 15, [1, 1]),
        (23, 23, [1, 1]),
        (24, 24, [2, 2]),
        (27, 27, [2, 2]),
        (28, 28, [3, 2]),
        (100, 100, [21, 17]),
    ],
)
def test_should_convert_ages_from_task_examples(
    cat_age: int,
    dog_age: int,
    expected: list,
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (31, 28, [3, 2]),
        (32, 29, [4, 3]),
        (35, 33, [4, 3]),
        (36, 34, [5, 4]),
    ],
)
def test_should_use_different_steps_for_cats_and_dogs(
    cat_age: int,
    dog_age: int,
    expected: list,
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


def test_should_return_zeros_when_ages_are_less_than_first_step() -> None:
    assert get_human_age(1, 14) == [0, 0]


def test_should_return_list_with_two_elements() -> None:
    result = get_human_age(15, 24)

    assert isinstance(result, list)
    assert len(result) == 2


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        (-1, -1),
        (-100, -5),
        (-1, 15),
        (15, -1),
    ],
)
def test_should_return_zero_when_age_is_negative(
    cat_age: int,
    dog_age: int,
) -> None:
    result = get_human_age(cat_age, dog_age)

    assert result[0] == (0 if cat_age < 15 else 1)
    assert result[1] == (0 if dog_age < 15 else 1)


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (1000, 1000, [246, 197]),
        (10 ** 6, 10 ** 6, [249996, 199997]),
    ],
)
def test_should_convert_very_large_ages(
    cat_age: int,
    dog_age: int,
    expected: list,
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        ("10", 10),
        (10, "10"),
        (None, 10),
        (10, None),
        ([10], 10),
    ],
)
def test_should_raise_type_error_when_age_has_incorrect_type(
    cat_age: object,
    dog_age: object,
) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)
