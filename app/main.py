def _is_valid_age(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _animal_years_to_human(age: int, step_after_24: int) -> int:
    if age < 15:
        return 0
    if age < 24:
        return 1
    return 2 + (age - 24) // step_after_24


def get_human_age(cat_age: int, dog_age: int) -> list[int]:
    """Convert cat and dog ages into human years."""
    if not (_is_valid_age(cat_age) and _is_valid_age(dog_age)):
        raise TypeError("cat_age and dog_age must be integers.")

    cat_human_age = _animal_years_to_human(cat_age, 4)
    dog_human_age = _animal_years_to_human(dog_age, 5)
    return [cat_human_age, dog_human_age]
