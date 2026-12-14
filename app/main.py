def get_human_age(
    cat_age: int,
    dog_age: int
) -> list:
    result = [0, 0]

    for amount in [
        15,
        9,
        [4, 5]
    ]:
        if isinstance(amount, list):
            cat_age_downvote, dog_age_downvote = amount
            can_downvote_cat = divmod(cat_age, cat_age_downvote)[0]
            can_downvote_dog = divmod(dog_age, dog_age_downvote)[0]

            result[0] += can_downvote_cat
            result[1] += can_downvote_dog

            return result

        can_downvote = divmod(cat_age, amount)[0]

        if can_downvote > 1:
            can_downvote = 1

        result[0] += can_downvote
        result[1] += can_downvote
        cat_age -= amount
        dog_age -= amount

        if cat_age <= 3 or result == [0, 0]:
            return result
