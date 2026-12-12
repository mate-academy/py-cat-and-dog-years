def _to_human(age: int, step: int) -> int:
    if not isinstance(age, int) or isinstance(age, bool):
        raise TypeError("Age must be an integer")
    if age < 15:
        return 0
    if age < 24:
        return 1
    return 2 + (age - 24) // step


def get_human_age(cat_age: int, dog_age: int) -> list:
    if cat_age < 0 or dog_age < 0:
        raise ValueError("Age cannot be negative")

    return [
        _to_human(cat_age, 4),
        _to_human(dog_age, 5),
    ]
