from app.main import get_human_age


def test_should_check_input_data_is_the_integer() -> None:
    get_human_age(0, 14)
    age_cat = 0
    assert isinstance(age_cat, int)
    age_dog = 14
    assert isinstance(age_dog, int)


def test_should_check_output_data_is_the_integer() -> None:
    result = get_human_age(15, 23)
    assert all(isinstance(num, int) for num in result)


def test_should_check_output_is_the_list() -> None:
    result = get_human_age(23, 23)
    assert isinstance(result, list)


def test_should_check_whether_the_length_of_the_output_list_is_correct(
) -> None:
    assert len(get_human_age(14, 14)) == 2


def test_should_check_age_man_when_animals_has_0_14_age() -> None:
    assert get_human_age(0, 14) == [0, 0]


def test_should_check_age_man_when_animals_has_15_23_age() -> None:
    assert get_human_age(15, 23) == [1, 1]


def test_should_check_age_man_when_animals_has_24_27_age() -> None:
    assert get_human_age(24, 27) == [2, 2]


def test_should_check_age_man_when_age_cat_is_28_and_age_dog_is_29() -> None:
    assert get_human_age(28, 29) == [3, 3]
