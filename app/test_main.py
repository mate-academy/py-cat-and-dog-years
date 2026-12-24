import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age,dog_age,expected",
    [
        pytest.param(0, 0, [0, 0], id="zero ages"),
        pytest.param(14, 14, [0, 0], id="under 15 years"),
        pytest.param(15, 15, [1, 1], id="first human year"),
        pytest.param(23, 23, [1, 1], id="before second human year"),
        pytest.param(24, 24, [2, 2], id="second human year"),
        pytest.param(27, 28, [2, 2], id="before third human year"),
        pytest.param(28, 29, [3, 3], id="third human year"),
        pytest.param(0, 24, [0, 2], id="cat zero, dog two"),
        pytest.param(24, 0, [2, 0], id="cat two, dog zero"),
        pytest.param(28, 14, [3, 0], id="different ranges: cat 3, dog 0"),
        pytest.param(100, 100, [21, 17], id="large ages"),
    ],
)
def test_get_human_age_valid(
    cat_age: int, dog_age: int, expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age,dog_age,expected",
    [
        pytest.param(-1, 0, [0, 0], id="negative cat age"),
        pytest.param(0, -1, [0, 0], id="negative dog age"),
        pytest.param(-5, -10, [0, 0], id="both ages negative"),
        pytest.param(-1, 24, [0, 2], id="negative cat with valid dog"),
        pytest.param(24, -1, [2, 0], id="valid cat with negative dog"),
    ],
)
def test_get_human_age_negative_ages(
    cat_age: int, dog_age: int, expected: list[int]
) -> None:
    assert get_human_age(cat_age, dog_age) == expected


@pytest.mark.parametrize(
    "cat_age,dog_age",
    [
        pytest.param("15", 15, id="cat age is str"),
        pytest.param(15, "15", id="dog age is str"),
        pytest.param(None, 15, id="cat age is None"),
        pytest.param(15, None, id="dog age is None"),
        pytest.param(15.5, 15, id="cat age is float"),
        pytest.param(True, 15, id="cat age is bool"),
        pytest.param([15], 15, id="cat age is list"),
    ],
)
def test_get_human_age_invalid_types(cat_age: object, dog_age: object) -> None:
    with pytest.raises(TypeError):
        get_human_age(cat_age, dog_age)  # type: ignore[arg-type]
