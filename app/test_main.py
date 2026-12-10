from app.main import get_human_age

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
def test_should_return_expected_ages_for_task_examples(
        cat_age: int,
        dog_age: int,
        expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (0, 0, [0, 0]),
        (1, 1, [0, 0]),
        (14, 14, [0, 0]),
    ],
)
def test_should_return_zero_when_age_is_less_than_15(
        cat_age: int,
        dog_age: int,
        expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (15, 15, [1, 1]),
        (16, 16, [1, 1]),
        (23, 23, [1, 1]),
    ],
)
def test_should_return_one_when_age_is_from_15_to_23(
        cat_age: int,
        dog_age: int,
        expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (24, 24, [2, 2]),
        (27, 27, [2, 2]),
    ],
)
def test_should_return_two_when_age_is_from_24_to_27(
        cat_age: int,
        dog_age: int,
        expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age, expected_cat",
    [(27, 2), (28, 3), (31, 3), (32, 4), (35, 4), (36, 5)],
)
def test_cat_should_get_extra_year_every_four_years_after_24(
        cat_age: int,
        expected_cat: int
) -> None:
    assert get_human_age(cat_age, 0)[0] == expected_cat


@pytest.mark.parametrize(
    "dog_age, expected_dog",
    [(28, 2), (29, 3), (33, 3), (34, 4), (38, 4), (39, 5)],
)
def test_dog_should_get_extra_year_every_five_years_after_24(
        dog_age: int,
        expected_dog: int
) -> None:
    assert get_human_age(0, dog_age)[1] == expected_dog


@pytest.mark.parametrize(
    "cat_age, dog_age, expected",
    [
        (14, 30, [0, 3]),
        (30, 14, [3, 0]),
        (15, 24, [1, 2]),
        (40, 20, [6, 1]),
    ],
)
def test_should_convert_cat_and_dog_ages_independently(
        cat_age: int,
        dog_age: int,
        expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


def test_should_return_list_of_two_elements() -> None:
    result = get_human_age(30, 30)
    assert isinstance(result, list)
    assert len(result) == 2
