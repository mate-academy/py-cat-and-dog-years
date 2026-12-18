def convert_to_human(
        animal_age: int,
        first_years: int,
        second_years: int,
        each_next_years: int
) -> int:
    if animal_age < first_years:
        return 0
    if animal_age < first_years + second_years:
        return 1
    return 2 + (animal_age - first_years - second_years) // each_next_years


def get_human_age(cat_age: int, dog_age: int) -> list:
    return [
        convert_to_human(cat_age, 15, 9, 4),
        convert_to_human(dog_age, 15, 9, 5),
    ]
