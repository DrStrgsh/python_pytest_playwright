import pytest
from playwright.sync_api import Page

from tests.helpers.ui.actions import add_first_inventory_item_to_cart, login, logout, open_cart, reset_app_state

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_cart_persists_after_reloging(public_page: Page, saucedemo_creds: tuple[str, str]) -> None:
    page = public_page
    username, password = saucedemo_creds
    page.goto("/")
    login(page, username=username, password=password)
    add_first_inventory_item_to_cart(page)
    assert page.locator(".shopping_cart_badge").inner_text() == "1"

    logout(page)
    login(page, username=username, password=password)
    assert page.locator(".shopping_cart_badge").inner_text() == "1"

    open_cart(page)
    assert page.locator(".cart_item").count() >= 1


def test_reset_app_state_clears_cart(authed_page: Page) -> None:
    page = authed_page
    page.goto("/inventory.html")
    add_first_inventory_item_to_cart(page)
    assert page.locator(".shopping_cart_badge").inner_text() == "1"

    reset_app_state(page)
    assert page.locator(".shopping_cart_badge").count() == 0

    open_cart(page)
    assert page.locator(".cart_item").count() == 0
