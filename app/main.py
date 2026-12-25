FIRST_HUMAN_YEAR = 15
SECOND_HUMAN_YEAR = 9
CAT_YEARS_PER_HUMAN_YEAR = 4
DOG_YEARS_PER_HUMAN_YEAR = 5


def convert_to_human(animal_age: int, years_per_human_year: int) -> int:
    if animal_age < FIRST_HUMAN_YEAR:
        return 0
    if animal_age < FIRST_HUMAN_YEAR + SECOND_HUMAN_YEAR:
        return 1
    remaining_years = animal_age - FIRST_HUMAN_YEAR - SECOND_HUMAN_YEAR
    return 2 + remaining_years // years_per_human_year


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
    return [
        convert_to_human(cat_age, CAT_YEARS_PER_HUMAN_YEAR),
        convert_to_human(dog_age, DOG_YEARS_PER_HUMAN_YEAR),
    ]
