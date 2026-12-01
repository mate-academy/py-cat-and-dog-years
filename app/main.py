def get_human_age(cat_age: int, dog_age: int) -> list[int]:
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
