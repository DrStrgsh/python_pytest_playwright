import pytest
from playwright.sync_api import Page

from tests.helpers.ui.actions import add_first_inventory_item_to_cart, open_cart, start_checkout

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_checkout_requires_first_name(authed_page: Page) -> None:
    page = authed_page
    page.goto("/inventory.html")
    add_first_inventory_item_to_cart(page)
    open_cart(page)
    start_checkout(page)
    page.get_by_test_id("lastName").fill("User")
    page.get_by_test_id("postalCode").fill("79000")
    page.get_by_test_id("continue").click()
    error = page.get_by_test_id("error")
    assert error.is_visible()
    assert "first name" in error.inner_text().lower()


def test_checkout_requires_last_name(authed_page: Page) -> None:
    page = authed_page
    page.goto("/inventory.html")
    add_first_inventory_item_to_cart(page)
    open_cart(page)
    start_checkout(page)
    page.get_by_test_id("firstName").fill("Test")
    page.get_by_test_id("postalCode").fill("79000")
    page.get_by_test_id("continue").click()
    error = page.get_by_test_id("error")
    assert error.is_visible()
    assert "last name" in error.inner_text().lower()


def test_checkout_requries_postal_code(authed_page: Page) -> None:
    page = authed_page
    page.goto("/inventory.html")
    add_first_inventory_item_to_cart(page)
    open_cart(page)
    start_checkout(page)
    page.get_by_test_id("firstName").fill("Test")
    page.get_by_test_id("lastName").fill("User")
    page.get_by_test_id("continue").click()
    error = page.get_by_test_id("error")
    assert error.is_visible()
    assert "postal code" in error.inner_text().lower()
