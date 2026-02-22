import httpx
import pytest

from tests.contracts.api.auth import AuthMeResponse
from tests.helpers.http import assert_status

pytestmark = [pytest.mark.api]


class TestAuthGet:
    def test_auth_me_with_bearer_token(self, api_client: httpx.Client, api_auth_headers: dict[str, str]) -> None:
        resp = api_client.get("/auth/me", headers=api_auth_headers)
        assert_status(resp, 200)

        me = AuthMeResponse.model_validate(resp.json())
        assert me.id > 0
        assert me.username


    def test_login_session_creates_auth_client(self, api_authed_client: httpx.Client) -> None:
        resp = api_authed_client.get("/products")
        assert_status(resp, 200)


    def test_auth_me_may_work_with_cookie_session(self, api_authed_client: httpx.Client) -> None:
        resp = api_authed_client.get("/auth/me")
        if resp.status_code == 200:
            me = AuthMeResponse.model_validate(resp.json())
            assert me.id > 0
            assert me.username
            return

        pytest.xfail(f"Cookie-session auth not supported by this API (status={resp.status_code})")


    def test_auth_me_without_auth_is_401_or_403(self, api_client: httpx.Client) -> None:
        resp = api_client.get("/auth/me")
        assert resp.status_code in (401, 403)


class TestAuthPost:
    def test_login_with_invalid_credentials_in_4xx(self, api_client: httpx.Client) -> None:
        resp = api_client.post(
            "/auth/login",
            json={"username": "not_a_real_user", "password": "wrong-pass"},
            headers={"Content-Type": "application/json"},
        )
        assert 400 <= resp.status_code < 500

        if resp.headers.get("content-type", "").startswith("application/json"):
            data = resp.json()
            assert not data.get("accessToken")
            assert not data.get("token")
