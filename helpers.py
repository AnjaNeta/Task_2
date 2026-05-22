import requests
from faker import Faker
import time
import random
from urls import REGISTER_URL, LOGIN_URL, USER_URL  

fake = Faker()


def generate_random_user():
    # Генерирует данные случайного пользователя с гарантированной уникальностью
    import uuid
    unique_id = str(uuid.uuid4())[:8]
    return {
        "email": f"test_{unique_id}@example.com",
        "password": f"Pass_{unique_id}",
        "name": fake.first_name()
    }


def create_user(payload):
    # Создаёт пользователя через API
    response = requests.post(REGISTER_URL, json=payload)  
    return response


def login_user(email, password):
    # Авторизует пользователя
    payload = {"email": email, "password": password}
    response = requests.post(LOGIN_URL, json=payload)  
    return response


def delete_user(access_token):
    # Удаляет пользователя по токену
    headers = {'Authorization': access_token}
    response = requests.delete(USER_URL, headers=headers)  
    return response


def get_user_data(access_token):
    # Получает данные пользователя по токену
    headers = {'Authorization': access_token}
    response = requests.get(USER_URL, headers=headers) 
    return response


def create_order_without_auth(ingredients):
    # Создаёт заказ без авторизации
    from urls import ORDERS_URL
    payload = {"ingredients": ingredients}
    response = requests.post(ORDERS_URL, json=payload)
    return response


def create_order_with_auth(ingredients, access_token):
    # Создаёт заказ c авторизацией
    from urls import ORDERS_URL
    payload = {"ingredients": ingredients}
    headers = {'Authorization': access_token}
    response = requests.post(ORDERS_URL, json=payload, headers=headers)
    return response

    