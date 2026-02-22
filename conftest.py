import os
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

import httpx
import pytest
from _pytest.fixtures import FixtureRequest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright

from tests.helpers.dummyjson_auth import DemoCreds, login_session, login_token
from tests.helpers.saucedemo_auth import ensure_saucedemo_storage_state
from tests.helpers.ui.actions import reset_app_state


@dataclass(frozen=True)
class Settings:
    api_base_url: str = os.getenv("API_BASE_URL", "https://dummyjson.com")
    ui_base_url: str = os.getenv("UI_BASE_URL", "https://www.saucedemo.com")


@pytest.fixture(scope="session")
def settings() -> Settings:
    return Settings()


@pytest.fixture(scope="session")
def api_client(settings: Settings) -> Iterator[httpx.Client]:
    timeout = httpx.Timeout(connect=5.0, read=10.0, write=10.0, pool=10.0)
    client = httpx.Client(
        base_url=settings.api_base_url,
        timeout=timeout,
        headers={"Accept": "application/json"},
        follow_redirects=True,
    )
    try:
        yield client
    finally:
        client.close()


@pytest.fixture(scope="session")
def demo_creds() -> DemoCreds:
    return DemoCreds()


@pytest.fixture(scope="session")
def api_authed_client(settings: Settings, demo_creds: DemoCreds) -> Iterator[httpx.Client]:
    client = login_session(base_url=settings.api_base_url, creds=demo_creds)
    try:
        yield client
    finally:
        client.close()


@pytest.fixture(scope="session")
def api_token(settings: Settings, demo_creds: DemoCreds) -> str:
    with httpx.Client(base_url=settings.api_base_url) as client:
        return login_token(client=client, creds=demo_creds)


@pytest.fixture(scope="function")
def api_auth_headers(api_token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {api_token}"}


@pytest.fixture(scope="session", autouse=True)
def _configure_test_id_attribute(playwright: Playwright) -> None:
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture(scope="session")
def saucedemo_creds() -> tuple[str, str]:
    return ("standard_user", "secret_sauce")


@pytest.fixture(scope="session")
def _storage_state_dir(tmp_path_factory: pytest.TempPathFactory) -> Path:
    return tmp_path_factory.mktemp("playwright_auth")


@pytest.fixture(scope="session")
def ui_storage_state_path(_storage_state_dir: Path) -> Path:
    worker = os.getenv("PYTEST_XDIST_WORKER", "master")

    return _storage_state_dir / f"storage_state_{worker}.json"


@pytest.fixture(scope="session")
def ui_storage_state(
    browser: Browser,
    settings: Settings,
    saucedemo_creds: tuple[str, str],
    ui_storage_state_path: Path,
) -> str:
    username, password = saucedemo_creds
    path = ensure_saucedemo_storage_state(
        browser=browser,
        ui_base_url=settings.ui_base_url,
        username=username,
        password=password,
        storage_state_path=ui_storage_state_path,
    )

    return str(path)


@pytest.fixture(scope="function")
def authed_context(browser: Browser, ui_storage_state: str, settings: Settings) -> Iterator[BrowserContext]:
    context = browser.new_context(
        storage_state=ui_storage_state,
        base_url=settings.ui_base_url,
    )
    try:
        yield context
    finally:
        context.close()


@pytest.fixture(scope="function")
def authed_page(authed_context: BrowserContext) -> Iterator[Page]:
    page = authed_context.new_page()
    try:
        yield page
    finally:
        page.close()


@pytest.fixture(autouse=True)
def _reset_app_state_before_ui_tests(request: FixtureRequest) -> None:
    if "authed_page" not in request.fixturenames:
        return

    page = request.getfixturevalue("authed_page")
    page.goto("/inventory.html")
    reset_app_state(page)
    assert page.locator(".shopping_cart_badge").count() == 0


@pytest.fixture(scope="function")
def public_context(browser: Browser, settings: Settings) -> Iterator[BrowserContext]:
    context = browser.new_context(
        base_url=settings.ui_base_url,
    )
    try:
        yield context
    finally:
        context.close()


@pytest.fixture(scope="function")
def public_page(public_context: BrowserContext) -> Iterator[Page]:
    page = public_context.new_page()
    try:
        yield page
    finally:
        page.close()
