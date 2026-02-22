from pathlib import Path


def ensure_saucedemo_storage_state(
    *,
    browser,
    ui_base_url: str,
    username: str,
    password: str,
    storage_state_path: Path,
) -> Path:
    if storage_state_path.exists():
        return storage_state_path

    context = browser.new_context()
    page = context.new_page()

    page.goto(ui_base_url)
    page.get_by_test_id("username").fill(username)
    page.get_by_test_id("password").fill(password)
    page.get_by_test_id("login-button").click()
    page.wait_for_url("**/inventory.html")

    context.storage_state(path=storage_state_path)
    context.close()

    return storage_state_path
