import allure
import pytest
import requests
from data import UserData
from urls import LOGIN_URL


@allure.feature('Логин пользователя')
class TestUserLogin:

    @allure.title('Логин под существующим пользователем')
    def test_login_existing_user_success(self, created_user):
        user_payload, access_token = created_user
        login_payload = {
            "email": user_payload['email'],
            "password": user_payload['password']
        }
        response = requests.post(LOGIN_URL, json=login_payload)  

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'accessToken' in response.json()
        assert 'refreshToken' in response.json()
        assert response.json()['user']['email'] == user_payload['email']
        assert response.json()['user']['name'] == user_payload['name']

    @allure.title('Логин с неверным логином и паролем')
    @pytest.mark.parametrize('wrong_field', ['email', 'password'])
    def test_login_with_wrong_credentials_fails(self, created_user, wrong_field):
        user_payload, access_token = created_user
        login_payload = {
            "email": user_payload['email'],
            "password": user_payload['password']
        }
        # Изменяем указанное поле на неверное значение
        login_payload[wrong_field] = "wrong_value"
        response = requests.post(LOGIN_URL, json=login_payload)  

        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == UserData.UNAUTHORIZED_ERROR

        