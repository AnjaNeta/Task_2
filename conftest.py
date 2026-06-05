import pytest
import requests
from helpers import create_user, delete_user, generate_random_user
from urls import INGREDIENTS_URL
from data import OrderData


@pytest.fixture(scope='session', autouse=True)
def load_ingredient_ids():
    # Фикстура: получает актуальные ID ингредиентов перед всеми тестами
    response = requests.get(INGREDIENTS_URL)
    
    if response.status_code != 200:
        pytest.fail(f"Не удалось загрузить ингредиенты. Код ответа: {response.status_code}")
        
    data = response.json()
    ingredients = data.get('data', [])
    
    if not ingredients:
        pytest.fail("Список ингредиентов пуст")
    OrderData.INGREDIENT_IDS["valid"] = [ingredient['_id'] for ingredient in ingredients[:2]]
    
    # Если ингредиенты не загрузились, тесты должны упасть
    return


@pytest.fixture
def created_user():
    # Фикстура: создаёт пользователя и удаляет его после теста
    payload = generate_random_user()
    response = create_user(payload)
    
    if response.status_code != 200:
        raise Exception(f"Не удалось создать пользователя: {response.json()}")
    
    access_token = response.json().get('accessToken')
    if access_token is None:
        raise Exception("Токен не получен при создании пользователя")
    
    yield payload, access_token
    
    # Удаление пользователя после теста
    delete_user(access_token)
  

