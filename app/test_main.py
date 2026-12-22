import pytest

from app.main import get_human_age


class TestGetHumanAge:
    @pytest.mark.parametrize(
        ("cat_age", "dog_age", "expected"),
        [
            (0, 0, [0, 0]),
            (14, 14, [0, 0]),
            (15, 15, [1, 1]),
            (23, 23, [1, 1]),
            (24, 24, [2, 2]),
            (27, 27, [2, 2]),
            (28, 28, [3, 2]),
            (100, 100, [21, 17]),
        ],
    )
    def test_provided_examples(
        self,
        cat_age: int,
        dog_age: int,
        expected: list[int],
    ) -> None:
        assert get_human_age(cat_age, dog_age) == expected

    @pytest.mark.parametrize(
        ("cat_age", "expected_cat_human_age"),
        [
            (1, 0),
            (14, 0),
            (15, 1),
            (16, 1),
            (23, 1),
            (24, 2),
            (27, 2),
            (28, 3),
            (31, 3),
            (32, 4),
            (100, 21),
        ],
    )
    def test_cat_age_boundaries(
        self,
        cat_age: int,
        expected_cat_human_age: int,
    ) -> None:
        result = get_human_age(cat_age, 0)
        assert result[0] == expected_cat_human_age
        assert result[1] == 0

    @pytest.mark.parametrize(
        ("dog_age", "expected_dog_human_age"),
        [
            (1, 0),
            (14, 0),
            (15, 1),
            (16, 1),
            (23, 1),
            (24, 2),
            (28, 2),
            (29, 3),
            (33, 3),
            (34, 4),
            (100, 17),
        ],
    )
    def test_dog_age_boundaries(
        self,
        dog_age: int,
        expected_dog_human_age: int,
    ) -> None:
        result = get_human_age(0, dog_age)
        assert result[0] == 0
        assert result[1] == expected_dog_human_age

    def test_independent_ages_and_return_type(self) -> None:
        result = get_human_age(29, 34)
        assert isinstance(result, list)
        assert len(result) == 2
        assert result == [3, 4]

    @pytest.mark.parametrize(
        ("cat_age", "dog_age"),
        [
            (-1, 0),
            (0, -1),
            (-5, -10),
        ],
    )
    def test_negative_ages_raise_error(
        self,
        cat_age: int,
        dog_age: int,
    ) -> None:
        with pytest.raises((ValueError, TypeError)):
            get_human_age(cat_age, dog_age)

    @pytest.mark.parametrize(
        ("cat_age", "dog_age"),
        [
            ("15", 10),
            (10, "15"),
            (None, 5),
            (5, None),
            (12.5, 10),
            (10, 12.5),
            (True, 5),
        ],
    )
    def test_invalid_types_raise_error(
        self,
        cat_age: object,
        dog_age: object,
    ) -> None:
        with pytest.raises((TypeError, ValueError)):
            get_human_age(cat_age, dog_age)  # type: ignore[arg-type]
