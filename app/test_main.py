import pytest
from app.main import get_human_age


@pytest.mark.parametrize(
   "cat_age,dog_age,result",
   [
       (0, 0, [0, 0]),
       (14, 14, [0, 0]),
       (15, 15, [1, 1]),
       (24, 24, [2, 2]),
       (28, 28, [3, 2]),
       (27, 27,[2, 2]),
       (28, 29, [3, 3]),
       (100, 100, [21, 17])
   ]
)
def test_different_value(cat_age: int, dog_age: int, result: list) -> None:
   assert (
       get_human_age(cat_age, dog_age) == result
   ), f"Numbers of {cat_age} and {dog_age} should be equal to {result}"
