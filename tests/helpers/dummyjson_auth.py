from dataclasses import dataclass

import httpx

from tests.contracts.api.auth import LoginResponse
from tests.helpers.http import ApiTestError, assert_status


@dataclass(frozen=True)
class DemoCreds:
    username: str = "emilys"
    password: str = "emilyspass"


def _build_client(base_url: str) -> httpx.Client:
    timeout = httpx.Timeout(connect=5.0, read=10.0, write=10.0, pool=10.0)

    return httpx.Client(
        base_url=base_url, timeout=timeout, headers={"Accept": "application/json"}, follow_redirects=True
    )


def login_session(*, base_url: str, creds: DemoCreds | None = None) -> httpx.Client:
    creds = creds or DemoCreds()
    client = _build_client(base_url)
    resp = client.post(
        "/auth/login",
        json={"username": creds.username, "password": creds.password},
        headers={"Content-Type": "application/json"},
    )
    assert_status(resp, 200)

    return client


def login_token(*, client: httpx.Client, creds: DemoCreds | None = None) -> str:
    creds = creds or DemoCreds()
    resp = client.post(
        "/auth/login",
        json={"username": creds.username, "password": creds.password},
        headers={"Content-Type": "application/json"},
    )
    assert_status(resp, 200)

    parsed = LoginResponse.model_validate(resp.json())
    if not parsed.accessToken:
        raise ApiTestError("Login response missing accessToken/token")

    return parsed.accessToken
