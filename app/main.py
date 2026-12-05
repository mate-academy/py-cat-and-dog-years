def calculate_age(animal_age: int, extra_step: int) -> int:
    if animal_age < 15:
        return 0
    if animal_age < 24:
        return 1
    return 2 + (animal_age - 24) // extra_step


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
    """
    if (
        not isinstance(cat_age, int)
        or not isinstance(dog_age, int)
        or isinstance(cat_age, bool)
        or isinstance(dog_age, bool)
    ):
        raise TypeError("Ages must be integers")

    return [
        calculate_age(cat_age, 4),
        calculate_age(dog_age, 5),
    ]
