def get_human_age(cat_age: int, dog_age: int) -> list:
    if not isinstance(cat_age, int) or not isinstance(dog_age, int):
        raise TypeError("Age must be an integer")

    if cat_age < 0 or dog_age < 0:
        raise ValueError("Age cannot be negative")

    cat_human_age = 0
    dog_human_age = 0

    if 15 <= cat_age < 24:
        cat_human_age += 1
    elif cat_age >= 24:
        cat_human_age = (cat_age - 24) // 4 + 2

    if 15 <= dog_age < 24:
        dog_human_age += 1
    elif dog_age >= 24:
        dog_human_age = (dog_age - 24) // 5 + 2

    return [cat_human_age, dog_human_age]
