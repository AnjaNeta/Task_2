import pytest
import requests
from helpers import create_user, delete_user, generate_random_user
from urls import USER_URL, INGREDIENTS_URL
from data import OrderData


@pytest.fixture(scope='session', autouse=True)
def load_ingredient_ids():
    """Фикстура: получает актуальные ID ингредиентов перед всеми тестами"""
    response = requests.get(INGREDIENTS_URL)
    if response.status_code == 200:
        data = response.json()
        ingredients = data.get('data', [])
        OrderData.INGREDIENT_IDS["valid"] = [ingredient['_id'] for ingredient in ingredients[:2]]
    
    # Если ингредиенты не загрузились, тесты должны упасть
    assert OrderData.INGREDIENT_IDS["valid"], "Не удалось загрузить ингредиенты для тестов"
    yield


@pytest.fixture
def created_user():
    """Фикстура: создаёт пользователя и удаляет его после теста."""
    payload = generate_random_user()
    response = create_user(payload)
    
    # Если пользователь не создался, тесты должны упасть
    assert response.status_code == 200, f"Не удалось создать пользователя: {response.json()}"
    
    access_token = response.json().get('accessToken')
    assert access_token is not None, "Токен не получен при создании пользователя"
    
    yield payload, access_token
    
    # Удаление пользователя после теста
    delete_user(access_token)

    