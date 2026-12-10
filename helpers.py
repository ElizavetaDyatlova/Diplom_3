import random
import string
import requests

BASE_URL = "https://stellarburgers.education-services.ru/api"
DEFAULT_PASSWORD = "password123"
DEFAULT_NAME = "Test User"

def generate_random_email():
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(10))
    return f"{random_string}@example.com"

def create_user(email, password=DEFAULT_PASSWORD, name=DEFAULT_NAME):
    payload = {"email": email, "password": password, "name": name}
    response = requests.post(f"{BASE_URL}/auth/register", json=payload)
    return response

def delete_user(token):
    """Удаляет пользователя по токену"""
    headers = {"Authorization": token}
    response = requests.delete(f"{BASE_URL}/auth/user", headers=headers)
    return response