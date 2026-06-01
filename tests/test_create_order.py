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
        
        with allure.step("Отправить запрос на создание заказа с авторизацией"):
            response = requests.post(ORDERS_URL, json=payload, headers=headers)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'order' in response.json()
        assert 'number' in response.json()['order']

    @allure.title('Создание заказа без авторизации')
    def test_create_order_without_auth_success(self):
        payload = {"ingredients": OrderData.INGREDIENT_IDS["valid"]}
        
        with allure.step("Отправить запрос на создание заказа без авторизации"):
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
        
        with allure.step("Отправить запрос на создание заказа c ингредиентами"):
            response = requests.post(ORDERS_URL, json=payload, headers=headers)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'order' in response.json()

    @allure.title('Создание заказа без ингредиентов')
    def test_create_order_without_ingredients_fails(self, created_user):
        user_payload, access_token = created_user
        payload = {"ingredients": []}
        headers = {'Authorization': access_token}
        
        with allure.step("Отправить запрос на создание заказа без ингредиентов"):
            response = requests.post(ORDERS_URL, json=payload, headers=headers)

        assert response.status_code == 400
        assert response.json()['success'] is False
        assert response.json()['message'] == OrderData.INGREDIENTS_REQUIRED_ERROR

    @allure.title('Создание заказа с неверным хешем ингредиентов')
    def test_create_order_with_invalid_ingredient_hash_fails(self, created_user):
        user_payload, access_token = created_user
        payload = {"ingredients": OrderData.INGREDIENT_IDS["invalid"]}
        headers = {'Authorization': access_token}
        
        with allure.step("Отправить запрос на создание заказа неверным хешем ингредиентов"):
            response = requests.post(ORDERS_URL, json=payload, headers=headers)
        assert response.status_code == 500


