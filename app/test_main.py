import pytest

from app.main import get_human_age


@pytest.mark.parametrize(
    "cat_age,dog_age,expected",
    [
        # Нульові та від'ємні значення
        pytest.param(0, 0, [0, 0], id="zero ages"),
        pytest.param(-1, -5, [0, 0], id="negative ages"),
        # Перший поріг: до 15 та рівно 15
        pytest.param(14, 14, [0, 0], id="just before first year"),
        pytest.param(15, 15, [1, 1], id="exact first year threshold"),
        # Другий поріг: до 24 та рівно 24
        pytest.param(23, 23, [1, 1], id="just before second year"),
        pytest.param(24, 24, [2, 2], id="exact second year threshold"),
        # Третій поріг: різна швидкість для кота (кожні 4) і собаки (кожні 5)
        pytest.param(27, 27, [2, 2], id="just before third cat year"),
        pytest.param(28, 28, [3, 2], id="cat hits 3, dog still 2"),
        pytest.param(28, 29, [3, 3], id="both hit 3 at different thresholds"),
        pytest.param(31, 33, [3, 3], id="just before fourth year for both"),
        pytest.param(32, 34, [4, 4], id="exact fourth year for both"),
        # Перевірка, що аргументи не переплутані місцями
        pytest.param(14, 29, [0, 3], id="different ranges: cat 0, dog 3"),
        pytest.param(28, 14, [3, 0], id="different ranges: cat 3, dog 0"),
        # Великі значення
        pytest.param(100, 100, [21, 17], id="large ages"),
    ],
)
def test_get_human_age(cat_age: int, dog_age: int, expected: list[int]) \
        -> None:
    assert get_human_age(cat_age, dog_age) == expected
