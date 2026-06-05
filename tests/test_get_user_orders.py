import allure
import requests
from urls import ORDERS_URL


@allure.feature('Получение заказов пользователя')
class TestGetUserOrders:

    @allure.title('Получение заказов авторизованного пользователя')
    def test_get_user_orders_with_auth_success(self, created_user):
        user_payload, access_token = created_user 
        headers = {'Authorization': access_token}
        response = requests.get(ORDERS_URL, headers=headers)

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'orders' in response.json()
        assert isinstance(response.json()['orders'], list)

    @allure.title('Получение заказов неавторизованного пользователя')
    def test_get_user_orders_without_auth_fails(self):
        response = requests.get(ORDERS_URL)

        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == "You should be authorised"
