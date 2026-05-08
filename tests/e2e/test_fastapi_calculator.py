import json
import re
from uuid import uuid4

import pytest
import requests


@pytest.fixture
def base_url(fastapi_server: str) -> str:
    return fastapi_server.rstrip("/")


def register_and_login(base_url: str) -> dict:
    user_data = {
        "first_name": "UI",
        "last_name": "Tester",
        "email": f"ui.{uuid4()}@example.com",
        "username": f"ui_{uuid4().hex}",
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


@pytest.mark.e2e
def test_dashboard_supports_exponentiation(page, base_url: str):
    token_data = register_and_login(base_url)

    page.add_init_script(
        f"""
        window.localStorage.setItem('access_token', {json.dumps(token_data['access_token'])});
        window.localStorage.setItem('refresh_token', {json.dumps(token_data['refresh_token'])});
        window.localStorage.setItem('token_expires', {json.dumps(token_data['expires_at'])});
        window.localStorage.setItem('user_id', {json.dumps(token_data['user_id'])});
        window.localStorage.setItem('username', {json.dumps(token_data['username'])});
        """
    )

    page.goto(f"{base_url}/dashboard")
    page.wait_for_selector("#calculationForm")

    page.select_option("#calcType", "exponentiation")
    page.fill("#calcInputs", "2, 3")
    page.click("#calculationForm button[type='submit']")

    page.wait_for_function(
        "document.querySelector('#calculationsTable') && document.querySelector('#calculationsTable').innerText.includes('exponentiation')"
    )

    row = page.locator("#calculationsTable tr", has_text="exponentiation").first
    row_text = row.text_content()
    assert row_text is not None
    assert "8" in row_text

    row.locator("a", has_text="Edit").click()
    page.wait_for_selector("#editCalculationForm")
    assert page.input_value("#calcType") == "exponentiation"

    page.fill("#calcInputs", "2, 4")
    page.click("button:has-text('Save Changes')")

    page.wait_for_url(re.compile(r".*/dashboard/view/.*"))
    page.wait_for_function(
        "document.querySelector('#calcDetails') && document.querySelector('#calcDetails').innerText.includes('16')"
    )

    details_text = page.locator("#calcDetails").text_content() or ""
    visual_text = page.locator("#calculationVisual").text_content() or ""

    assert "exponentiation" in details_text.lower()
    assert "16" in details_text
    assert "^" in visual_text
