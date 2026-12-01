def get_human_age(cat_age: int, dog_age: int) -> list[int]:
    if not isinstance(cat_age, int) or isinstance(cat_age, bool):
        raise TypeError("cat_age must be an int")
    if not isinstance(dog_age, int) or isinstance(dog_age, bool):
        raise TypeError("dog_age must be an int")
    if cat_age < 0 or dog_age < 0:
        raise ValueError("ages must be non-negative")

    def convert(age: int, step: int) -> int:
        if age < 15:
            return 0
        human = 1
        age -= 15
        if age < 9:
            return human
        human += 1
        age -= 9
        human += age // step
        return human

    return [convert(cat_age, 4), convert(dog_age, 5)]
