import pytest
import requests
import allure
import data
from helpers import login_courier
from data import BASE_URL

class TestCreateCourier:
    @allure.title("Создание курьера возвращает ok: true")
    def test_create_courier_returns_ok_true(self, courier):
        with allure.step('Создание курьера'):
            login_pass  = courier
            login_resp = login_courier(login_pass[0], login_pass[1])
        assert login_resp.status_code == 200
        assert "id" in login_resp.json()
        
    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier_fails(self, courier):
        with allure.step('Создание курьера'):
            login_pass = courier
            payload = {"login": login_pass[0], "password": login_pass[1], "firstName": login_pass[2]}
        with allure.step('Создание дубликата курьера'):
            response = requests.post(data.COURIER_CREATE, json=payload)
        assert response.status_code == 409
        assert "Этот логин уже используется" in response.json().get("message", "")

    @pytest.mark.parametrize("payload", [{"login": "testuser"}, {"password":"12345678"}])
    @allure.title("Создание курьера без обязательных полей")
    def test_create_courier_missing_fields_fails(self, payload):
        with allure.step('Создание курьера'):
            response = requests.post(data.COURIER_CREATE, json=payload)
        assert response.status_code == 400
        assert "Недостаточно данных" in response.json().get("message", "") 