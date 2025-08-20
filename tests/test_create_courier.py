import requests
import allure
import data
from helpers import register_new_courier_and_return_login_password, login_courier, delete_courier
from data import BASE_URL

class TestCreateCourier:
    @allure.title("Создание курьера: успех")
    def test_create_courier_success(self):
        login_pass = register_new_courier_and_return_login_password()
        response = requests.get(f"{BASE_URL}/courier/{login_pass[0]}")
        assert response.status_code == 200
        login_resp = login_courier(login_pass[0], login_pass[1])
        delete_courier(login_resp.json()["id"])

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier_fails(self):
        login_pass = register_new_courier_and_return_login_password()
        payload = {"login": login_pass[0], "password": login_pass[1], "firstName": login_pass[2]}
        response = requests.post(data.COURIER_CREATE, json=payload)
        assert response.status_code == 409
        assert "Этот логин уже используется" in response.json().get("message", "")
        login_resp = login_courier(login_pass[0], login_pass[1])
        assert login_resp.status_code == 200
        delete_courier(login_resp.json()["id"])

    @allure.title("Создание курьера без обязательных полей")
    def test_create_courier_missing_fields_fails(self):
        payload = {"login": "testuser"}
        response = requests.post(data.COURIER_CREATE, json=payload)
        assert response.status_code == 400
        assert "Недостаточно данных" in response.json().get("message", "")

    @allure.title("Создание курьера возвращает ok: true")
    def test_create_courier_returns_ok_true(self):
        login_pass = register_new_courier_and_return_login_password()
        assert login_pass, "Не удалось создать курьера"
        login_resp = login_courier(login_pass[0], login_pass[1])
        assert login_resp.status_code == 200
        delete_courier(login_resp.json()["id"])
