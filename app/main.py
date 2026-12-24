def _calc_animal_age(age: int, next_year_step: int) -> int:
    if age < 15:
        return 0
    if age < 24:
        return 1
    return 2 + (age - 24) // next_year_step


def get_human_age(cat_age: int, dog_age: int) -> list[int]:
    if isinstance(cat_age, bool) or isinstance(dog_age, bool):
        raise TypeError("Ages must be integers, not booleans.")
    if not isinstance(cat_age, int) or not isinstance(dog_age, int):
        raise TypeError("Ages must be integers.")

    return [
        _calc_animal_age(cat_age, 4),
        _calc_animal_age(dog_age, 5),
    ]
