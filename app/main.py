def _to_human_years(age: int, years_per_extra_year: int) -> int:
    if age < 15:
        return 0
    if age < 24:
        return 1
    return 2 + (age - 24) // years_per_extra_year


def get_human_age(cat_age: int, dog_age: int) -> list[int]:
    """Return the cat and dog ages in whole human years, in that order."""
    return [_to_human_years(cat_age, 4), _to_human_years(dog_age, 5)]
