def get_human_age(cat_age: int, dog_age: int) -> list:
    if not isinstance(cat_age, int) or not isinstance(dog_age, int):
        raise TypeError
    if cat_age < 0 or dog_age < 0:
        raise ValueError
    cat_human_age = 0
    dog_human_age = 0
    if cat_age > 14:
        cat_human_age = 1
        cat_age -= 15
        if cat_age > 8:
            cat_human_age = 2
            cat_age -= 9
            cat_human_age += cat_age // 4
    if dog_age > 14:
        dog_human_age = 1
        dog_age -= 15
        if dog_age > 8:
            dog_human_age = 2
            dog_age -= 9
            dog_human_age += dog_age // 5

    return [cat_human_age, dog_human_age]
