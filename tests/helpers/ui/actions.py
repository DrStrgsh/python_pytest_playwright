from playwright.sync_api import Page

"""
Yes, I know that the Remove button, like other components,
has a data-test id, but I specifically use methods other than
get_by_test_id for demonstration purposes.
"""


def login(page: Page, *, username: str, password: str) -> None:
    page.get_by_test_id("username").fill(username)
    page.get_by_test_id("password").fill(password)
    page.get_by_test_id("login-button").click()
    page.wait_for_url("**/inventory.html")


def logout(page: Page) -> None:
    page.locator("#react-burger-menu-btn").click()
    logout_link = page.get_by_test_id("logout-sidebar-link")
    logout_link.wait_for(state="visible")
    logout_link.click()
    page.wait_for_url("**/")


def reset_app_state(page: Page) -> None:
    page.locator("#react-burger-menu-btn").click()
    reset_link = page.get_by_test_id("reset-sidebar-link")
    reset_link.wait_for(state="visible")
    reset_link.click()
    page.locator("#react-burger-cross-btn").click()


def add_first_inventory_item_to_cart(page: Page) -> None:
    first_item = page.locator(".inventory_item").first
    first_item.get_by_role("button", name="Add to cart").click()


def remove_first_inventory_item_from_cart(page: Page) -> None:
    first_item = page.locator(".inventory_item").first
    first_item.get_by_role("button", name="Remove").click()


def open_cart(page: Page) -> None:
    page.locator(".shopping_cart_link").click()
    page.wait_for_url("**/cart.html")


def start_checkout(page: Page) -> None:
    page.get_by_test_id("checkout").click()
    page.wait_for_url("**/checkout-step-one.html")


def fill_checkout_info(page: Page, *, first_name: str, last_name: str, postal_code: str) -> None:
    page.get_by_test_id("firstName").fill(first_name)
    page.get_by_test_id("lastName").fill(last_name)
    page.get_by_test_id("postalCode").fill(postal_code)


def continue_checkout(page: Page) -> None:
    page.get_by_test_id("continue").click()
    page.wait_for_url("**/checkout-step-two.html")


def finish_checkout(page: Page) -> None:
    page.get_by_test_id("finish").click()
    page.wait_for_url("**/checkout-complete.html")
