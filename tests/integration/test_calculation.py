from uuid import uuid4

import pytest
import requests

from app.models.calculation import Calculation, Exponentiation


@pytest.fixture
def base_url(fastapi_server: str) -> str:
    return fastapi_server.rstrip("/")


def register_and_login(base_url: str) -> dict:
    user_data = {
        "first_name": "Expo",
        "last_name": "Tester",
        "email": f"expo.{uuid4()}@example.com",
        "username": f"expo_{uuid4().hex}",
        "password": "SecurePass123!",
        "confirm_password": "SecurePass123!",
    }

    reg_response = requests.post(f"{base_url}/auth/register", json=user_data)
    assert reg_response.status_code == 201, reg_response.text

    login_response = requests.post(
        f"{base_url}/auth/login",
        json={"username": user_data["username"], "password": user_data["password"]},
    )
    assert login_response.status_code == 200, login_response.text
    return login_response.json()


def test_create_exponentiation_calculation(base_url: str):
    token_data = register_and_login(base_url)
    response = requests.post(
        f"{base_url}/calculations",
        json={"type": "exponentiation", "inputs": [2, 3]},
        headers={"Authorization": f"Bearer {token_data['access_token']}"},
    )

    assert response.status_code == 201, response.text
    payload = response.json()
    assert payload["type"] == "exponentiation"
    assert payload["result"] == 8


def test_update_exponentiation_calculation(base_url: str):
    token_data = register_and_login(base_url)
    headers = {"Authorization": f"Bearer {token_data['access_token']}"}

    create_response = requests.post(
        f"{base_url}/calculations",
        json={"type": "exponentiation", "inputs": [2, 3]},
        headers=headers,
    )
    assert create_response.status_code == 201, create_response.text
    calc_id = create_response.json()["id"]

    update_response = requests.put(
        f"{base_url}/calculations/{calc_id}",
        json={"inputs": [2, 4]},
        headers=headers,
    )

    assert update_response.status_code == 200, update_response.text
    payload = update_response.json()
    assert payload["inputs"] == [2, 4]
    assert payload["result"] == 16


def test_update_exponentiation_with_invalid_inputs_returns_400(base_url: str):
    token_data = register_and_login(base_url)
    headers = {"Authorization": f"Bearer {token_data['access_token']}"}

    create_response = requests.post(
        f"{base_url}/calculations",
        json={"type": "exponentiation", "inputs": [3, 2]},
        headers=headers,
    )
    assert create_response.status_code == 201, create_response.text
    calc_id = create_response.json()["id"]

    update_response = requests.put(
        f"{base_url}/calculations/{calc_id}",
        json={"inputs": [3, 2, 1]},
        headers=headers,
    )

    assert update_response.status_code == 400, update_response.text
    assert "Exponentiation requires exactly two numbers" in update_response.json()["detail"]


def test_exponentiation_model_and_factory():
    calc = Calculation.create("exponentiation", uuid4(), [2, 5])

    assert isinstance(calc, Exponentiation)
    assert calc.get_result() == 32
