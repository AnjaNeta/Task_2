import allure
import pytest
import requests
from data import UserData
from helpers import generate_random_user
from urls import USER_URL


@allure.feature('Изменение данных пользователя')
class TestUserUpdate:

    @allure.title('Изменение email пользователя с авторизацией')
    def test_update_user_email_with_auth_success(self, created_user):
        user_payload, access_token = created_user  
        new_email = generate_random_user()['email']
        update_payload = {"email": new_email}
        headers = {'Authorization': access_token}
        response = requests.patch(USER_URL, json=update_payload, headers=headers)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert response.json()['user']['email'] == new_email
        assert response.json()['user']['name'] == user_payload['name']  # имя не изменилось

    @allure.title('Изменение имени пользователя с авторизацией')
    def test_update_user_name_with_auth_success(self, created_user):
        user_payload, access_token = created_user  
        new_name = generate_random_user()['name']
        update_payload = {"name": new_name}
        headers = {'Authorization': access_token}
        response = requests.patch(USER_URL, json=update_payload, headers=headers)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert response.json()['user']['name'] == new_name
        assert response.json()['user']['email'] == user_payload['email']  # email не изменился

    @allure.title('Изменение данных пользователя без авторизации')
    @pytest.mark.parametrize('field_to_update', ['email', 'name'])
    def test_update_user_without_auth_fails(self, created_user, field_to_update):
        user_payload, access_token = created_user  
        new_value = generate_random_user()[field_to_update]
        update_payload = {field_to_update: new_value}
        response = requests.patch(USER_URL, json=update_payload)

        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == UserData.UPDATE_UNAUTHORIZED_ERROR

        