def get_human_age(cat_age: int, dog_age: int) -> list:
    if type(cat_age) is not int or type(dog_age) is not int:
        raise TypeError("Age must be an integer")
    cat_human_age: int = 0
    dog_human_age: int = 0
    if cat_age < 15:
        cat_human_age = 0
    elif cat_age < 24:
        cat_human_age = 1
    elif cat_age == 24:
        cat_human_age = 2
    else:
        cat_human_age = (cat_age - 24) // 4 + 2

    if dog_age < 15:
        dog_human_age = 0
    elif dog_age < 24:
        dog_human_age = 1
    elif dog_age == 24:
        dog_human_age = 2
    else:
        dog_human_age = (dog_age - 24) // 5 + 2

    return [cat_human_age, dog_human_age]
