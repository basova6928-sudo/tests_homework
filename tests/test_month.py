import pytest
from month import check_month  

@pytest.mark.parametrize(
    "month, expected_result",
    [
        (12, "Зима"),
        (1, "Зима"),
        (2, "Зима"),

        (3, "Весна"),
        (4, "Весна"),
        (5, "Весна"),

        (6, "Лето"),
        (7, "Лето"),
        (8, "Лето"),

        (9, "Осень"),
        (10, "Осень"),
        (11, "Осень"),

        (0, "Некорректный номер месяца"),
        (13, "Некорректный номер месяца"),
        (-1, "Некорректный номер месяца"),
    ]
)
def test_check_month(month, expected_result):
  
    result = check_month(month)
    assert result == expected_result
