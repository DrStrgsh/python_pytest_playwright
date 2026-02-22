import pytest
from playwright.sync_api import Page

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def _select_sort(page: Page, value: str) -> None:
    page.get_by_test_id("product-sort-container").select_option(value)


def _extract_item_names(page: Page) -> list[str]:
    names = page.locator(".inventory_item_name")
    return [names.nth(i).inner_text() for i in range(names.count())]


def _extract_prices(page: Page) -> list[float]:
    prices = page.locator(".inventory_item_price")
    out: list[float] = []
    for i in range(prices.count()):
        text = prices.nth(i).inner_text()
        out.append(float(text.replace("$", "")))
    return out


def test_inventory_sort_name_az(authed_page: Page) -> None:
    page = authed_page
    page.goto("/inventory.html")
    _select_sort(page, "az")
    names = _extract_item_names(page)
    assert names == sorted(names, key=str.lower)


def test_inventory_sort_name_za(authed_page: Page) -> None:
    page = authed_page
    page.goto("/inventory.html")
    _select_sort(page, "za")
    names = _extract_item_names(page)
    assert names == sorted(names, key=str.lower, reverse=True)


def test_inventory_sort_by_price_low_to_high(authed_page: Page) -> None:
    page = authed_page
    page.goto("/inventory.html")
    _select_sort(page, "lohi")
    prices = _extract_prices(page)
    assert prices == sorted(prices)


def test_inventory_sort_inventory_price_hight_to_low(authed_page: Page) -> None:
    page = authed_page
    page.goto("/inventory.html")
    _select_sort(page, "hilo")
    prices = _extract_prices(page)
    assert prices == sorted(prices, reverse=True)
