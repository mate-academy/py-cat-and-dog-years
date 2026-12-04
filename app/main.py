def _convert_single_age(age: int, step_after_24: int) -> int :
    if age < 15:
        return 0
    if age < 24:
        return 1
    return 2 + (age - 24) // step_after_24


def get_human_age(cat_age: int, dog_age: int) -> list:
    if not isinstance(cat_age, int) or isinstance(cat_age, bool):
        raise TypeError("cat_age must be an integer")
    if not isinstance(dog_age, int) or isinstance(dog_age, bool):
        raise TypeError("dog_age must be an integer")

    return [
        _convert_single_age(cat_age, 4),
        _convert_single_age(dog_age, 5),
    ]
