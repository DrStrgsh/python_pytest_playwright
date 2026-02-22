import pytest
from playwright.sync_api import Page

from tests.helpers.ui.actions import add_first_inventory_item_to_cart, open_cart, remove_first_inventory_item_from_cart

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_remove_item_from_cart(authed_page: Page) -> None:
    page = authed_page
    page.goto("/inventory.html")
    first_item = page.locator(".inventory_item").first
    add_first_inventory_item_to_cart(page)
    badge = page.locator(".shopping_cart_badge")
    assert badge.is_visible()
    assert badge.inner_text() == "1"

    remove_first_inventory_item_from_cart(page)
    assert page.locator(".shopping_cart_badge").count() == 0
    assert first_item.get_by_role("button", name="Add to cart").is_visible()

    open_cart(page)
    assert page.locator(".cart_item").count() == 0
