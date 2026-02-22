import pytest
from playwright.sync_api import Page

from tests.helpers.ui.actions import (
    add_first_inventory_item_to_cart,
    continue_checkout,
    fill_checkout_info,
    finish_checkout,
    open_cart,
    start_checkout,
)

pytestmark = [pytest.mark.ui, pytest.mark.smoke]


def test_checkout_happy_path(authed_page: Page) -> None:
    page = authed_page
    page.goto("/inventory.html")
    items = page.locator(".inventory_item")
    assert items.count() >= 1

    add_first_inventory_item_to_cart(page)
    assert page.locator(".shopping_cart_badge").inner_text() == "1"

    open_cart(page)
    cart_items = page.locator(".cart_item")
    assert cart_items.count() == 1

    start_checkout(page)
    fill_checkout_info(page, first_name="Test", last_name="User", postal_code="79000")
    continue_checkout(page)
    assert page.locator(".cart_item").count() == 1

    finish_checkout(page)
    header = page.locator(".complete-header")
    assert header.is_visible()
    assert "thank you" in header.inner_text().lower()
