import allure
import pytest
import requests
from data import OrderData
from urls import ORDERS_URL


@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Создание заказа с авторизацией')
    def test_create_order_with_auth_success(self, created_user):
        user_payload, access_token = created_user
        payload = {"ingredients": OrderData.INGREDIENT_IDS["valid"]}
        headers = {'Authorization': access_token}
        response = requests.post(ORDERS_URL, json=payload, headers=headers)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'order' in response.json()
        assert 'number' in response.json()['order']

    @allure.title('Создание заказа без авторизации')
    def test_create_order_without_auth_success(self):
        payload = {"ingredients": OrderData.INGREDIENT_IDS["valid"]}
        response = requests.post(ORDERS_URL, json=payload)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'order' in response.json()
        assert 'number' in response.json()['order']

    @allure.title('Создание заказа с ингредиентами')
    def test_create_order_with_ingredients_success(self, created_user):
        user_payload, access_token = created_user
        payload = {"ingredients": OrderData.INGREDIENT_IDS["valid"]}
        headers = {'Authorization': access_token}
        response = requests.post(ORDERS_URL, json=payload, headers=headers)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'order' in response.json()

    @allure.title('Создание заказа без ингредиентов')
    def test_create_order_without_ingredients_fails(self, created_user):
        user_payload, access_token = created_user
        payload = {"ingredients": []}
        headers = {'Authorization': access_token}
        response = requests.post(ORDERS_URL, json=payload, headers=headers)

        assert response.status_code == 400
        assert response.json()['success'] is False
        assert response.json()['message'] == OrderData.INGREDIENTS_REQUIRED_ERROR

    @allure.title('Создание заказа с неверным хешем ингредиентов')
    def test_create_order_with_invalid_ingredient_hash_fails(self, created_user):
        user_payload, access_token = created_user
        payload = {"ingredients": OrderData.INGREDIENT_IDS["invalid"]}
        headers = {'Authorization': access_token}
        response = requests.post(ORDERS_URL, json=payload, headers=headers)
        # По документации, сервер возвращает 500 Internal Server Error
        assert response.status_code == 500

