import pytest
from age import check_age  

@pytest.mark.parametrize(
    "age, expected_result",
    [
        (18, "Доступ разрешён"),
        (25, "Доступ разрешён"),
        (17, "Доступ запрещён"),
        (0, "Доступ запрещён"),
    ]
)
def test_check_age(age, expected_result):

    result = check_age(age)
    assert result == expected_result
