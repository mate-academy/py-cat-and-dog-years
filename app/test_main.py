from app.main import get_human_age


def test_calculates_years_correctly() -> None:
    assert get_human_age(28, 10) == [3, 0]
