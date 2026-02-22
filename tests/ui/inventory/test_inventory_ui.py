import pytest
from playwright.sync_api import Page

from tests.helpers.ui.actions import open_cart

pytestmark = [pytest.mark.ui, pytest.mark.smoke]


def test_inventory_add_first_item_to_cart(authed_page: Page) -> None:
    page = authed_page
    page.goto("/inventory.html")
    items = page.locator(".inventory_item")
    assert items.count() >= 1

    add_btn = items.first.get_by_role("button", name="Add to cart")
    add_btn.click()
    badge = page.locator(".shopping_cart_badge")
    assert badge.inner_text() == "1"

    open_cart(page)
    cart_items = page.locator(".cart_item")
    assert cart_items.count() >= 1
