import allure
import random
import string
import requests
from data.urls import API_BASE_URL
from data.test_data import DEFAULT_PASSWORD, DEFAULT_NAME

@allure.step("Генерация случайного email")
def generate_random_email():
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(10))
    return f"{random_string}@example.com"

@allure.step("Создание пользователя через API")
def create_user(email, password, name):
    payload = {"email": email, "password": password, "name": name}
    response = requests.post(f"{API_BASE_URL}/auth/register", json=payload)
    return response

@allure.step("Логин пользователя через API")
def login_user(email, password):
    payload = {"email": email, "password": password}
    response = requests.post(f"{API_BASE_URL}/auth/login", json=payload)
    return response

@allure.step("Удаление пользователя через API")   
def delete_user(token):
    headers = {"Authorization": token}
    response = requests.delete(f"{API_BASE_URL}/auth/user", headers=headers)
    return response