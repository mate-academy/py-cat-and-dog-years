import pytest
from app import main


# General tests

@pytest.mark.parametrize(
    "cat_age,dog_age",
    [
        ("15", 15),
        (15, "15"),
        (15.5, 15),
        (15, None),
    ]
)
def test_should_raise_type_error_for_invalid_types(
    cat_age: int, dog_age: int
) -> None:
    with pytest.raises(TypeError):
        main.get_human_age(cat_age, dog_age)


@pytest.mark.parametrize(
    "cat_age,dog_age",
    [
        (-1, 15),
        (15, -1),
        (-1, -1),
    ]
)
def test_should_raise_value_error_for_negative_ages(
    cat_age: int, dog_age: int
) -> None:
    with pytest.raises(ValueError):
        main.get_human_age(cat_age, dog_age)


# Cat age tests


@pytest.mark.parametrize(
    "cat_years,result",
    [
        (0, [0, 0]),
        (14, [0, 0]),
        (15, [1, 0]),
    ]
)
def test_first_15_cat_years_converted_to_human_properly(
    cat_years: int, result: list
) -> None:
    assert main.get_human_age(cat_years, 0) == result, (
        "first 15 cat years calculated in a wrong way!"
    )


@pytest.mark.parametrize(
    "cat_years,result",
    [
        (16, [1, 0]),
        (23, [1, 0]),
        (24, [2, 0]),
    ]
)
def test_between_16_and_24_cat_years_converted_to_human_properly(
    cat_years: int, result: list
) -> None:
    assert main.get_human_age(cat_years, 0) == result, (
        "cat years between 15 and 24 calculated in a wrong way!"
    )


@pytest.mark.parametrize(
    "cat_years,result",
    [
        (25, [2, 0]),
        (27, [2, 0]),
        (28, [3, 0]),
        (31, [3, 0]),
        (32, [4, 0]),
        (35, [4, 0]),
        (36, [5, 0]),
        (100, [21, 0]),

    ]
)
def test_past_24_cat_years_converted_to_human_properly(
    cat_years: int, result: list
) -> None:
    assert main.get_human_age(cat_years, 0) == result, (
        "cat years past 24 calculated in a wrong way!"
    )

# Dog age test


@pytest.mark.parametrize(
    "dog_years,result",
    [
        (14, [0, 0]),
        (15, [0, 1]),
    ]
)
def test_first_15_dog_years_converted_to_human_properly(
    dog_years: int, result: list
) -> None:
    assert main.get_human_age(0, dog_years) == result, (
        "first 15 dog years calculated in a wrong way!"
    )


@pytest.mark.parametrize(
    "dog_years,result",
    [
        (16, [0, 1]),
        (23, [0, 1]),
        (24, [0, 2]),
    ]
)
def test_between_16_and_24_dog_years_converted_to_human_properly(
    dog_years: int, result: list
) -> None:
    assert main.get_human_age(0, dog_years) == result, (
        "dog years between 15 and 24 calculated in a wrong way!"
    )


@pytest.mark.parametrize(
    "dog_years,result",
    [
        (25, [0, 2]),
        (28, [0, 2]),
        (29, [0, 3]),
        (32, [0, 3]),
        (33, [0, 3]),
        (34, [0, 4]),
        (38, [0, 4]),
        (39, [0, 5]),
        (100, [0, 17]),
    ]
)
def test_past_24_dog_years_converted_to_human_properly(
    dog_years: int, result: list
) -> None:
    assert main.get_human_age(0, dog_years) == result, (
        "dog years past 24 calculated in a wrong way!"
    )
