import pytest
import requests

from data import Data
from url import URL
from user import CreateUser as C, TokenUser as T, LoginUser as L, DeleteUser as D

def _make_user_fixture(scope, payload=None):
    @pytest.fixture(scope=scope)
    def _user_fixture(received_payload=payload):
        # Регистрируем пользователя
        response, used_payload = C.register_new_user(received_payload)

        try:
            # Передаём управление тесту
            yield response, used_payload
        finally:
            # Блок finally гарантирует выполнение кода даже при падении теста
            try:
                # Пытаемся авторизоваться, чтобы получить токен
                auth_response = L.get_auth(used_payload)
                if auth_response.status_code == Data.StatusCodes.OK:
                    access_token = T.get_access_token(auth_response)
                    # Удаляем пользователя
                    D.delete_user_by_token(access_token)
            except Exception as e:
                print(f"Не удалось удалить пользователя: {e}")
    return _user_fixture

create_user_function = _make_user_fixture('function')
create_user_class = _make_user_fixture('class')
create_valid_user = _make_user_fixture('class', Data.payload_valid)

