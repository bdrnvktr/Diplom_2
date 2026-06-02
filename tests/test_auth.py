import pytest
import allure
from data import Data, StatusCodes as code, ResponseMessages as RM
from user import CreateUser as C, LoginUser as L

@allure.feature("Авторизация")
class TestLogin:

    @allure.story("Успешная авторизация")
    @allure.title("Проверка успешной авторизации")
    def test_successful_login(self):
        with allure.step("Создаем нового пользователя"):
            _, payload = C.register_new_user()
        with allure.step("Выполняем авторизацию"):
            response = L.get_auth(payload)
        with allure.step("Проверяем результат"):
            assert response.status_code == code.OK
            assert response.json()['success'] == True

    @allure.story("Неверная авторизация")
    @pytest.mark.parametrize("payload", Data.payload_wrong_credentials)
    def test_invalid_credentials(self, payload):
        with allure.step(f"Попытка авторизации с неверными данными {payload}"):
            response = L.get_auth(payload)
        with allure.step("Проверяем результат"):
            assert response.status_code == code.UNAUTHORIZED
            assert response.json()['message'] == RM.INVALID_LOGIN
