import pytest
from auth import check_auth  

@pytest.mark.parametrize(
    "login, password, expected_result",
    [
        ("admin", "password", "Добро пожаловать"),
        
        ("admin", "555", "Доступ ограничен"),
        ("4444", "password", "Доступ ограничен"),
        ("", "", "Доступ ограничен"),
    ]
)
def test_check_auth(login, password, expected_result):
    
    result = check_auth(login, password)
    assert result == expected_result, f"Ошибка для {login}/{password}: ожидаемый результат {expected_result} не совпадает с полученным {result}"
