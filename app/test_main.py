import pytest

from app import main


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
def test_examples_from_task(
    cat_age: int,
    dog_age: int,
    expected: list[int],
) -> None:
    assert main.get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, expected",
    [
        (14, 0),
        (15, 1),
        (23, 1),
        (24, 2),
        (27, 2),
        (28, 3),
        (31, 3),
        (32, 4),
        (100, 21),
    ],
)
def test_cat_age_conversion(cat_age: int, expected: int) -> None:
    assert main.get_human_age(cat_age, 0)[0] == expected


@pytest.mark.parametrize(
    "dog_age, expected",
    [
        (0, 0),
        (14, 0),
        (15, 1),
        (23, 1),
        (24, 2),
        (28, 2),
        (29, 3),
        (33, 3),
        (34, 4),
        (100, 17),
    ],
)
def test_dog_age_conversion(dog_age: int, expected: int) -> None:
    assert main.get_human_age(0, dog_age)[1] == expected


def test_should_return_list_with_two_elements() -> None:
    result = main.get_human_age(30, 30)
    assert isinstance(result, list)
    assert len(result) == 2


def test_cat_and_dog_ages_should_not_affect_each_other() -> None:
    assert main.get_human_age(28, 0) == [3, 0]
    assert main.get_human_age(0, 29) == [0, 3]


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        (-1, -1),
        (-15, -15),
        (-100, 0),
        (0, -100),
    ],
)
def test_negative_ages_should_give_zero_human_years(
    cat_age: int,
    dog_age: int,
) -> None:
    assert main.get_human_age(cat_age, dog_age) == [0, 0]


@pytest.mark.parametrize(
    "cat_age, dog_age",
    [
        ("15", 15),
        (15, "15"),
        (None, 15),
        (15, None),
        ([15], 15),
        (15, [15]),
    ],
)
def test_incorrect_types_should_raise_type_error(
    cat_age: object,
    dog_age: object,
) -> None:
    with pytest.raises(TypeError):
        main.get_human_age(cat_age, dog_age)
