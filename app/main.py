def get_human_age(cat_age: int, dog_age: int) -> list:
    human_age = []
    count_cat_age = 0
    count_dog_age = 0
    if not isinstance(cat_age, int) or not isinstance(dog_age, int):
        raise TypeError
    if cat_age < 0 or dog_age < 0:
        raise ValueError
    if cat_age >= 24:
        while cat_age >= 24:
            count_cat_age += 1
            cat_age -= 4
        human_age.append(count_cat_age + 1)
    elif cat_age < 15:
        human_age.append(0)
    else:
        human_age.append(1)
    if dog_age >= 24:
        while dog_age >= 24:
            count_dog_age += 1
            dog_age -= 5
        human_age.append(count_dog_age + 1)
    elif dog_age < 15:
        human_age.append(0)
    else:
        human_age.append(1)
    return human_age
