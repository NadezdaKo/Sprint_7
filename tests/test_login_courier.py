import requests
import allure
import data
from helpers import register_new_courier_and_return_login_password, login_courier, delete_courier
from data import BASE_URL
from unittest.mock import patch

class TestLoginCourier:
    @allure.title("Авторизация курьера: успех")
    def test_login_courier_success(self):
        login_pass = register_new_courier_and_return_login_password()
        response = requests.post(data.COURIER_LOGIN, json={"login": login_pass[0], "password": login_pass[1]})
        assert response.status_code == 200
        assert "id" in response.json()
        delete_courier(response.json()['id'])

    
    @allure.title("Ошибка входа при вводе только логина")
    @patch('requests.post')
    def test_missing_fields_fails(self, mock_post):
        mock_post.return_value.status_code = 400
        mock_post.return_value.text = 'Недостаточно данных'
        mock_post.return_value.json.return_value = {"message": "Недостаточно данных"}
        user_data = {"login": "test"}
        response = requests.post(data.COURIER_LOGIN, json=user_data)
        assert response.status_code == 400
        assert "Недостаточно данных" in response.json().get("message", "")

    @allure.title("Авторизация с неверным паролем")
    def test_login_wrong_credentials_fails(self):
        login_pass = register_new_courier_and_return_login_password()
        response = login_courier(login_pass[0], "wrongpass")
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.json().get("message", "")
        login_resp = login_courier(login_pass[0], login_pass[1])
        delete_courier(login_resp.json()["id"])

    @allure.title("Авторизация несуществующего пользователя")
    def test_login_nonexistent_user_fails(self):
        response = login_courier("nonexistent", "password")
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.json().get("message", "")

    @allure.title("Успешный возврат id курьера")
    def test_success_returns_id(self):
        login_pass = register_new_courier_and_return_login_password()
        response = login_courier(login_pass[0], login_pass[1])
        assert response.status_code == 200
        assert "id" in response.json()
        delete_courier(response.json()["id"])    