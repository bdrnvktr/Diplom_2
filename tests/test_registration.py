import requests
import allure
import pytest
from data import Data, StatusCodes as code, ResponseMessages as RM
from user import CreateUser as C

@allure.feature("Регистрация")
class TestUser:

    @allure.story("Создание уникального пользователя")
    @allure.title("Проверка создания уникального пользователя")
    def test_create_unique_user(self, create_user_function):
        with allure.step("Получаем данные зарегистрированного пользователя через фикстуру"):
            response, _ = create_user_function

        with allure.step("Проверяем результат"):
            assert response.status_code == code.OK
            assert response.json()['success'] == True
            assert 'user' in response.json()
            assert 'accessToken' in response.json()
            assert 'refreshToken' in response.json()

    @allure.story("Создание существующего пользователя")
    @allure.title("Проверка создания существующего пользователя")
    def test_create_existing_user(self, create_user_function):
        with allure.step("Создаём пользователя через фикстуру"):
            _, payload = create_user_function

        with allure.step("Попытка повторного создания"):
            response_tuple = C.register_new_user(payload)
            response = response_tuple[0]

        with allure.step("Проверяем результат"):
            assert response.status_code == code.FORBIDDEN
            assert response.json()['message'] == RM.USER_ALREADY_EXISTS

    @allure.story("Создание пользователя с неполными данными")
    @pytest.mark.parametrize("payload", Data.payload_with_empty_field)
    def test_create_user_missing_field(self, payload, create_user_function):
        with allure.step(f"Попытка создания пользователя с неполными данными {payload}"):
            response, _ = C.register_new_user(payload)

        with allure.step("Проверяем результат"):
            assert response.status_code == code.FORBIDDEN
            assert response.json()['message'] == RM.MISSING_REQUIRED_FIELD
