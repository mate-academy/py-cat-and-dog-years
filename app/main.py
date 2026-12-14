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
    new_list = []
    base_age = 24
    age_man_cat = 2
    age_man_dog = 2
    if not isinstance(cat_age, int) or not isinstance(dog_age, int):
        raise TypeError
    if 0 <= cat_age < 15:
        new_list.append(0)
    elif 15 <= cat_age < 24:
        new_list.append(1)
    elif cat_age >= 24:
        extra_years_cat = (cat_age - base_age) // 4
        age_man_cat += extra_years_cat
        new_list.append(age_man_cat)
    if 0 <= dog_age < 15:
        new_list.append(0)
    elif 15 <= dog_age < 24:
        new_list.append(1)
    elif dog_age >= 24:
        extra_years_dog = (dog_age - base_age) // 5
        age_man_dog += extra_years_dog
        new_list.append(age_man_dog)

    return new_list
