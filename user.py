import requests
from url import URL
from data import Data

class CreateUser:
    @staticmethod
    def register_new_user(payload=None):
        if payload is None:
            payload = {
                "email": Data.post_name + Data.domen,
                "password": Data.password,
                "name": Data.name
            }
        response = requests.post(URL.CREATE_USER, json=payload)
        return response, payload

class LoginUser:
    
    @staticmethod
    def get_auth(payload):
        if len(payload) == 3:
            payload = {
                "email": payload["email"],
                "password": payload["password"]
            }
        return requests.post(URL.LOGIN_USER, json=payload)

class TokenUser:
    @staticmethod
    def get_access_token(response):
        return response.json()['accessToken']

class DeleteUser:
    @staticmethod
    def delete_user_by_token(access_token):
        return requests.delete(URL.DELETE_USER, headers={'Authorization': access_token})
