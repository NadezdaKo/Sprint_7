import pytest
import allure
from helpers import register_new_courier_and_return_login_password, cancel_order
from data import BASE_URL

class TestCreateOrder:
    @pytest.mark.parametrize("color", [["BLACK"], ["GREY"], ["BLACK", "GREY"], []])
    @allure.title("Создание заказа с разными цветами")
    def test_create_order_with_colors(self, order):
        with allure.step('Создание заказа'):
            response = order
        assert response.status_code == 201
        assert "track" in response.json()