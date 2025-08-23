import requests
import random
import string
import data
import allure


@allure.step("Регистрация нового курьера")
def register_new_courier_and_return_login_password():
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    login_pass = []

    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    response = requests.post(f'{data.BASE_URL}/api/v1/courier', json=payload)

    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    return login_pass

@allure.step("Создание заказа с цветом")
def create_order(color):
    payload = {
        "firstName": "Test",
        "lastName": "User",
        "address": "123 Street",
        "metroStation": 4,
        "phone": "+1234567890",
        "rentTime": 5,
        "deliveryDate": "2025-08-18",
        "comment": "Test",
        "color": color
    }
    return requests.post(data.ORDER_CREATE, json=payload)

@allure.step("Авторизация курьера")
def login_courier(login, password):
    payload = {"login": login, "password": password}
    return requests.post(data.COURIER_LOGIN, json=payload)

@allure.step("Удаление курьера")
def delete_courier(courier_id):
    return requests.delete(f"{data.COURIER_DELETE}/{courier_id}")

@allure.step("Отмена заказа с трек-номером")
def cancel_order(track):
    return requests.put(f"{data.ORDER_CANCEL}?track={track}")

@allure.step("Принятие заказа курьером")
def accept_order(order_id, courier_id):
    return requests.put(f"{data.BASE_URL}/api/v1/orders/accept/{order_id}?courierId={courier_id}")

@allure.step("Получение заказа по трек-номеру")
def get_order_by_track(track):
    return requests.get(f"{data.BASE_URL}/api/v1/orders/track?t={track}")