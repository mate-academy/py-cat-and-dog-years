def get_human_age(cat_age: int, dog_age: int) -> list:
    if (
            not isinstance(cat_age, int) or isinstance(cat_age, bool)
            or not isinstance(dog_age, int) or isinstance(dog_age, bool)
    ):
        raise TypeError("Age must be an integer")
    if cat_age < 0 or dog_age < 0:
        raise ValueError("Age must be positive")

    def convert_age(age: int, extra_years_rate: int) -> int:
        if age < 15:
            return 0
        elif age < 24:
            return 1
        else:
            return 2 + (age - 24) // extra_years_rate
    return [convert_age(cat_age, 4), convert_age(dog_age, 5)]
