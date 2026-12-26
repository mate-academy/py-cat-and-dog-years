def get_human_age(cat_age: int, dog_age: int) -> list:
    """
    Convert cat and dog ages to human years.

    Rules:
    Cat: first 15 years = 1 human year, next 9 = +1, then every 4 = +1
    Dog: first 15 years = 1 human year, next 9 = +1, then every 5 = +1

    Args:
        cat_age: Cat's age in cat years
        dog_age: Dog's age in dog years

    Returns:
        List with [cat_human_age, dog_human_age]

    Examples:
        get_human_age(0, 0) == [0, 0]
        get_human_age(15, 15) == [1, 1]
        get_human_age(24, 24) == [2, 2]
    """

    res = [0, 0]

    res[0] = _convert_cat_years_to_human_years(cat_age)
    res[1] = _convert_dog_years_to_human_years(dog_age)

    return res


def _convers_shared_years_to_human_years(age: int) -> int:
    res = 0

    if age >= 24:
        res = 2
    elif age >= 15:
        res = 1
    if age < 15:
        res = 0

    return res


def _convert_cat_years_to_human_years(cat_age: int) -> int:
    res = 0

    res = _convers_shared_years_to_human_years(cat_age)
    if cat_age > 24:
        res += (cat_age - 24) // 4

    return res


def _convert_dog_years_to_human_years(dog_age: int) -> int:
    res = 0

    res = _convers_shared_years_to_human_years(dog_age)
    if dog_age > 24:
        res += (dog_age - 24) // 5

    return res
