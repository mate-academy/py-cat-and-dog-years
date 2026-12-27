def get_human_age(cat_age: int, dog_age: int) -> list[int]:
    def convert_age(age: int, years_per_human_year: int) -> int:
        if not isinstance(age, int):
            raise TypeError("Age must be an integer")

        if age < 15:
            return 0
        if age < 24:
            return 1
        return 2 + (age - 24) // years_per_human_year

    return [convert_age(cat_age, 4), convert_age(dog_age, 5)]
