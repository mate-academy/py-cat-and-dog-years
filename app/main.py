def get_human_age(cat_age: int, dog_age: int) -> list:
    if not isinstance(cat_age, int) or not isinstance(dog_age, int):
        raise TypeError
    if cat_age < 0 or dog_age > 0:
        raise ValueError
    
    cat_human_age = 0
    dog_human_age = 0

    if cat_age >= 15:
        cat_human_age += 1
    if cat_age >= 24:
        cat_human_age += 1
    if cat_age > 24:
        cat_human_age += (cat_age - 24) // 4

    if dog_age >= 15:
        dog_human_age += 1
    if dog_age >= 24:
        dog_human_age += 1
    if dog_age > 24:
        dog_human_age += (dog_age - 24) // 5

    return [cat_human_age, dog_human_age]
