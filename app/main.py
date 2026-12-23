def _human_years(age: int, interval: int) -> int:
    if age < 15:
        return 0
    if age < 24:
        return 1
    return 2 + (age - 24) // interval


def get_human_age(cat_age: int, dog_age: int) -> list[int]:
    return [_human_years(cat_age, 4), _human_years(dog_age, 5)]
