def get_human_age(cat_age: int, dog_age: int) -> list:
    input_check(cat_age)
    input_check(dog_age)
    dog_human_age = calc_age(dog_age, 5)
    cat_human_age = calc_age(cat_age, 4)
    return [cat_human_age, dog_human_age]


def calc_age(age: int, step: int) -> int:
    if age < 15:
        return 0
    if age < 24:
        return 1
    return 2 + (age - 24) // step


def input_check(age: int) -> None:
    if not isinstance(age, int):
        raise TypeError("Input must be an integer")
    if age < 0:
        raise ValueError("Input must be a valid age")
    if age > 150:
        raise ValueError("Input must be a reasonable age")
