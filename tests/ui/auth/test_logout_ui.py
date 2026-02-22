import pytest
from playwright.sync_api import Page

from tests.helpers.ui.actions import logout

pytestmark = [pytest.mark.ui, pytest.mark.smoke]


def test_logout_redirects_to_login_and_protects_inventory(authed_page: Page) -> None:
    page = authed_page
    page.goto("/inventory.html")
    assert page.locator(".inventory_list").is_visible()

    logout(page)
    page.goto("/inventory.html")
    page.wait_for_url("**/")
    assert page.get_by_test_id("login-button").is_visible()
