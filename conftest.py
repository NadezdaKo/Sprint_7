import pytest
import requests
from data import BASE_URL
from helpers import register_new_courier_and_return_login_password, login_courier, delete_courier, create_order, cancel_order

@pytest.fixture
def courier():
    login_pass = register_new_courier_and_return_login_password()
    yield login_pass
    if login_pass:
        response = login_courier(login_pass[0], login_pass[1])
        if response.status_code == 200:
            courier_id = response.json()["id"]
            delete_courier(courier_id)
            
@pytest.fixture
def order():
    response = requests.post(f"{BASE_URL}/api/v1/orders", json=create_order)
    track = response.json()["track"] if response.status_code == 201 else None
    yield track
    if track:
        cancel_order(track)