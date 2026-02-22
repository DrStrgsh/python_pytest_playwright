import pytest
from playwright.sync_api import Page

from tests.helpers.ui.actions import login

pytestmark = [pytest.mark.ui, pytest.mark.smoke]


def test_login_invalid_password_shows_error(public_page: Page, saucedemo_creds: tuple[str, str]) -> None:
    page = public_page
    username, _ = saucedemo_creds
    page.goto("/")
    page.get_by_test_id("username").fill(username)
    page.get_by_test_id("password").fill("wrong-password")
    page.get_by_test_id("login-button").click()
    error = page.get_by_test_id("error")
    assert error.is_visible()
    assert "Epic sadface" in error.inner_text()


def test_login_valid_credentials_redirects_to_inventory(public_page: Page, saucedemo_creds: tuple[str, str]) -> None:
    page = public_page
    username, password = saucedemo_creds
    page.goto("/")
    login(page, username=username, password=password)
    assert page.locator(".inventory_list").is_visible()
