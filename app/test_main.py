import pytest

from app.main import get_human_age


def test_should_raise_value_error_for_negative_cat_age() -> None:
    with pytest.raises(ValueError):
        get_human_age(-1, 15)


def test_should_raise_value_error_for_negative_dog_age() -> None:
    with pytest.raises(ValueError):
        get_human_age(15, -1)


def test_should_raise_type_error_for_string_cat_age() -> None:
    with pytest.raises(TypeError):
        get_human_age("15", 15)


def test_should_raise_type_error_for_string_dog_age() -> None:
    with pytest.raises(TypeError):
        get_human_age(15, "15")
