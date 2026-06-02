import requests
from url import URL

class Order:
    @staticmethod
    def create_order(payload, access_token=None):
        headers = {}
        if access_token:
            headers['Authorization'] = access_token
            
        return requests.post(URL.CREATE_ORDER, json=payload, headers=headers)

