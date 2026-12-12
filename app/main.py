def get_human_age(cat_age: int, dog_age: int) -> list:

    if not type(cat_age) is int or not type(dog_age) is int:
        raise TypeError

    if cat_age < 0 or dog_age < 0:
        raise ValueError

    cat_age_in_human_years = 0
    dog_age_in_human_years = 0

    if cat_age >= 15:
        cat_age_in_human_years += 1

    if dog_age >= 15:
        dog_age_in_human_years += 1

    if cat_age >= 24:
        cat_age_in_human_years += 1
        if cat_age > 24:
            cat_remaining_years = cat_age - 24
            cat_age_in_human_years += cat_remaining_years // 4

    if dog_age >= 24:
        dog_age_in_human_years += 1
        if dog_age > 24:
            dog_remaining_years = dog_age - 24
            dog_age_in_human_years += dog_remaining_years // 5

    return [cat_age_in_human_years, dog_age_in_human_years]
