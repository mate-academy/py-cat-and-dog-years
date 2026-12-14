def get_human_age(cat_age: int, dog_age: int) -> list[int]:
    if (
        type(cat_age) is not int
        or type(dog_age) is not int
    ):
        raise TypeError("Cat age and dog age should be of type int")

    return [
        convert_to_human(cat_age, 4),
        convert_to_human(dog_age, 5),
    ]


def convert_to_human(animal_age: int, next_year_step: int) -> int:
    if animal_age < 15:
        return 0
    if animal_age < 24:
        return 1
    return 2 + (animal_age - 24) // next_year_step
