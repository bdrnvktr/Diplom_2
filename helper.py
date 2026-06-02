import random
import string
from data import Data

class Generator:
    @staticmethod
    def generate_random_string(length):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for _ in range(length))

    @staticmethod
    def generate_credentials(email=None):
        if not email:
            email = Generator.generate_random_string(10) + Data.domen
            
        return {
            "email": email,
            "password": Data.password,
            "name": Data.name
        }
