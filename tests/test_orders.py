import pytest
import allure
from data import Data, StatusCodes as code, ResponseMessages as RM
from user import LoginUser as L, TokenUser as T
from order import Order

@allure.feature("Создание заказов")
class TestOrders:

    @allure.story("Создание заказа авторизованным пользователем")
    @allure.title("Проверка создания заказа авторизованным пользователем")
    def test_create_order_authorized(self, create_valid_user):
        with allure.step("Получаем данные пользователя"):
            _, payload = create_valid_user
        with allure.step("Выполняем авторизацию"):
            auth_response = L.get_auth(payload)
            access_token = T.get_access_token(auth_response)
        with allure.step("Создаем заказ"):
            response = Order.create_order(Data.order_payload_valid_id_ingredients, access_token)
        with allure.step("Проверяем результат"):
            assert response.status_code == code.OK
            assert response.json()['success'] == True

    @allure.story("Создание заказа неавторизованным пользователем")
    @allure.title("Проверка создания заказа без авторизации")
    def test_create_order_unauthorized(self):
        with allure.step("Попытка создания заказа без токена"):
            response = Order.create_order(Data.order_payload_valid_id_ingredients)
        with allure.step("Проверяем результат"):
            assert response.status_code == code.UNAUTHORIZED

    @allure.story("Создание заказа с валидными ингредиентами")
    @allure.title("Проверка создания заказа с корректными ингредиентами")
    def test_create_order_with_ingredients(self, create_valid_user):
        with allure.step("Получаем данные пользователя"):
            _, payload = create_valid_user
        with allure.step("Выполняем авторизацию"):
            auth_response = L.get_auth(payload)
            access_token = T.get_access_token(auth_response)
        with allure.step("Создаем заказ с ингредиентами"):
            response = Order.create_order(Data.order_payload_valid_id_ingredients, access_token)
        with allure.step("Проверяем результат"):
            assert response.status_code == code.OK
            assert 'order' in response.json()
            assert 'number' in response.json()['order']

    @allure.story("Создание заказа без ингредиентов")
    @allure.title("Проверка создания заказа без ингредиентов")
    def test_create_order_without_ingredients(self, create_valid_user):
        with allure.step("Получаем данные пользователя"):
            _, payload = create_valid_user
        with allure.step("Выполняем авторизацию"):
            auth_response = L.get_auth(payload)
            access_token = T.get_access_token(auth_response)
        with allure.step("Попытка создания заказа без ингредиентов"):
            response = Order.create_order(Data.order_payload_without_ingredients, access_token)
        with allure.step("Проверяем результат"):
            assert response.status_code == code.BAD_REQUEST
            assert response.json()['message'] == RM.NO_INGREDIENTS

    @allure.story("Создание заказа с неверными ингредиентами")
    @allure.title("Проверка создания заказа с некорректными ID ингредиентов")
    def test_create_order_invalid_ingredients(self, create_valid_user):
        with allure.step("Получаем данные пользователя"):
            _, payload = create_valid_user
        with allure.step("Выполняем авторизацию"):
            auth_response = L.get_auth(payload)
            access_token = T.get_access_token(auth_response)
        with allure.step("Попытка создания заказа с неверными ID"):
            response = Order.create_order(Data.order_payload_wrong_id_ingredients, access_token)
        with allure.step("Проверяем результат"):
            assert response.status_code == code.INT_SERV_ERR
