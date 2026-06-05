import allure
import pytest
import requests
from data import UserData
from helpers import generate_random_user, create_user
from urls import USER_URL


@allure.feature('Создание пользователя')
class TestUserCreation:

    @allure.title('Создание уникального пользователя')
    def test_create_unique_user_success(self):
        payload = generate_random_user()
        response = create_user(payload)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert response.json()['user']['email'] == payload['email']
        assert response.json()['user']['name'] == payload['name']
        assert 'accessToken' in response.json()

        # Очистка: удаляем созданного пользователя
        access_token = response.json().get('accessToken')
        if access_token:
            requests.delete(USER_URL, headers={'Authorization': access_token})

    @allure.title('Создание пользователя, который уже зарегистрирован')
    def test_create_existing_user_fails(self, created_user):
        existing_user_payload, access_token = created_user 
        response = create_user(existing_user_payload)

        assert response.status_code == 403
        assert response.json()['success'] is False
        assert response.json()['message'] == UserData.USER_ALREADY_EXISTS_ERROR

    @allure.title('Создание пользователя без обязательного поля')
    @pytest.mark.parametrize('field_to_remove', ['email', 'password', 'name'])
    def test_create_user_missing_field_fails(self, field_to_remove):
        payload = generate_random_user()
        del payload[field_to_remove]
        response = create_user(payload)

        assert response.status_code == 403
        assert response.json()['success'] is False
        assert response.json()['message'] == UserData.REQUIRED_FIELDS_ERROR

        