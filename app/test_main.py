import pytest
from app.main import get_human_age


class TestGetHumanAge:
    @pytest.mark.parametrize(
        "cat_age, dog_age, expected",
        [
            (0, 0, [0, 0]),
            (1, 1, [0, 0]),
            (14, 14, [0, 0]),
            (0, 14, [0, 0]),
            (14, 0, [0, 0])
        ],
        ids=["zero_age",
             "minimum_positive_age",
             "upper_boundary",
             "different_ages_1",
             "different_ages_2",
             ],
    )
    def test_should_convert_age_below_fifteen(
            self,
            cat_age: int,
            dog_age: int,
            expected: list
    ) -> None:
        assert get_human_age(cat_age, dog_age) == expected


class TestGetHumanAgeOlder:
    @pytest.mark.parametrize(
        "cat_age, dog_age, expected",
        [
            (15, 15, [1, 1]),
            (23, 23, [1, 1]),
            (0, 15, [0, 1]),
            (15, 0, [1, 0]),
            (23, 0, [1, 0]),
            (0, 23, [0, 1]),
            (15, 23, [1, 1]),
            (23, 15, [1, 1]),
        ],
        ids=["one_year",
             "amost_two_year",
             "diff_one_year",
             "diff_year_one",
             "diff_almost_two_years",
             "diff_two_almost_years",
             "diff_one_almost_two_years",
             "diff_almost_two_one_years"
             ],
    )
    def test_should_convert_age_fifteen_twenty_four(
            self,
            cat_age: int,
            dog_age: int,
            expected: list
    ) -> None:
        assert get_human_age(cat_age, dog_age) == expected


class TestGetHumanAgeOldest:
    @pytest.mark.parametrize(
        "cat_age, dog_age, expected",
        [
            (24, 24, [2, 2]),
            (24, 0, [2, 0]),
            (0, 24, [0, 2])
        ],
        ids=["two_two_years",
             "two_one_years",
             "one_two_years",
             ],
    )
    def test_should_convert_age_twenty_four(
            self,
            cat_age: int,
            dog_age: int,
            expected: list
    ) -> None:
        assert get_human_age(cat_age, dog_age) == expected

    @pytest.mark.parametrize(
        "cat_age, expected",
        [
            (25, 2),
            (27, 2),
            (28, 3),
            (31, 3),
            (32, 4),
            (100, 21)
        ],
        ids=["twenty_tfive_cat_years",
             "twenty_seven_cat_years",
             "twenty_eight_cat_years",
             "thirty_one_cat_years",
             "thirty_two_cat_years",
             "hundred_cat_years"
             ],
    )
    def test_should_convert_cat_age_above_twenty_four(
            self,
            cat_age: int,
            expected: int
    ) -> None:
        result = get_human_age(cat_age, 0)
        assert result[0] == expected

    @pytest.mark.parametrize(
        "dog_age, expected",
        [
            (25, 2),
            (29, 3),
            (33, 3),
            (34, 4),
            (100, 17),
            (103, 17),
        ],
        ids=["twenty_five_dog_years",
             "twenty_nine_dog_years",
             "thirty_three_dog_years",
             "thirty_four_dog_years",
             "hundred_dog_years",
             "hundred_three_dog_years"
             ],
    )
    def test_should_convert_dog_age_above_twenty_four(
            self,
            dog_age: int,
            expected: int
    ) -> None:
        age_age = get_human_age(0, dog_age)
        assert age_age[1] == expected

    @pytest.mark.parametrize(
        "cat_age, dog_age, expected",
        [
            (28, 28, [3, 2]),
            (28, 29, [3, 3]),
            (32, 32, [4, 3]),
            (32, 34, [4, 4]),
            (36, 36, [5, 4]),
            (39, 39, [5, 5]),
            (100, 100, [21, 17]),
            (101, 103, [21, 17]),
            (10000, 10000, [2496, 1997])
        ],
        ids=["first_increase_cat_age",
             "first_dog_increase_age",
             "second_increase_cat_age",
             "second_dog_increase_age",
             "third_increase_cat_years",
             "third_dog_increase_years",
             "large_numbers",
             "throw_away_remainder",
             "very_large_numbers"
             ],
    )
    def test_should_convert_cat_dog_age_simultaneously(
            self,
            cat_age: int,
            dog_age: int,
            expected: list
    ) -> None:
        both_ages = get_human_age(cat_age, dog_age)
        assert both_ages == expected

    @pytest.mark.parametrize(
        "cat_age, dog_age, expected",
        [
            (-1, -1, [0, 0]),
            (-10, 29, [0, 3]),
            (28, -10, [3, 0]),
            (-10, -10, [0, 0])
        ],
        ids=["both_negative-nums",
             "first_negativ_num",
             "second_negativ_num",
             "two_negativ_nums",
             ]
    )
    def test_should_handle_negativ_ages(
            self,
            cat_age: int,
            dog_age: int,
            expected: list
    ) -> None:
        assert get_human_age(cat_age, dog_age) == expected


class TestGetHumanAgeIndependence:

    def test_should_convert_cat_dog_age_independent(
            self,
    ) -> None:
        first_result = get_human_age(28, 15)
        second_result = get_human_age(28, 100)
        assert first_result[0] == second_result[0]


class TestGetHumanAgeErrors:
    @pytest.mark.parametrize(
        "cat_age, dog_age",
        [
            ("28", 29),
            (28, "29"),
            (None, 29),
            (28, None),
            ([], 29),
            (29, [])
        ],
        ids=[
            "str_error",
            "second_str_error",
            "first_none_error",
            "second_none_error",
            "list_error",
            "second_list_error"
        ],
    )
    def test_should_raise_typeerror(
            self,
            cat_age: int,
            dog_age: int,

    ) -> None:
        with pytest.raises(TypeError):
            get_human_age(cat_age, dog_age)
