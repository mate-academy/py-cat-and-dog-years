def get_human_age(cat_age: int, dog_age: int) -> list:
    cat_human_age = converting_the_age_of_one_animal(cat_age, 4)
    dog_human_age = converting_the_age_of_one_animal(dog_age, 5)
    return [cat_human_age, dog_human_age]


def converting_the_age_of_one_animal(age: int, step: int) -> int:
    if age < 15:
        return 0
    elif 15 <= age <= 23:
        return 1
    else:
        return 2 + (age - 24) // step
