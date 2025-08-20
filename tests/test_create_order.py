import pytest
import requests
import allure
import data
from helpers import register_new_courier_and_return_login_password, cancel_order
from data import BASE_URL

class TestCreateOrder:
    @pytest.mark.parametrize("color", [["BLACK"], ["GREY"], ["BLACK", "GREY"], []])
    @allure.title("Создание заказа с разными цветами")
    def test_create_order_with_colors(self, color):
        response = requests.post(data.ORDER_CREATE, json=color)
        assert response.status_code == 201
        assert "track" in response.json()
        cancel_order(response.json()["track"])