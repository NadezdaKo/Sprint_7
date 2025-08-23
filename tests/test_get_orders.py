import requests
import allure
import data
from helpers import register_new_courier_and_return_login_password
from data import BASE_URL

class TestGetOrders:
    @allure.title("Получение списка заказов")
    def test_get_orders_list(self):
        with allure.step('Отправка запроса'):
            response = requests.get(data.ORDER_LIST)
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)