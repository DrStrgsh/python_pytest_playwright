import httpx
import pytest

from tests.contracts.api.users import User, UsersResponse
from tests.factories.users import create_user
from tests.helpers.http import assert_status

pytestmark = [pytest.mark.api]


class TestUsersGet:
    def test_users_list_contract(self, api_client: httpx.Client) -> None:
        resp = api_client.get("/users", params={"limit": 10, "skip": 0})
        assert_status(resp, 200)

        data = UsersResponse.model_validate(resp.json())
        assert data.total >= 1
        assert data.limit == 10
        assert data.skip == 0
        assert len(data.users) >= 1

        u0 = data.users[0]
        assert u0.id >= 0
        assert u0.username


    def test_users_get_by_id_contract(self, api_client: httpx.Client) -> None:
        """DummyJSON use mock data, so I just imitate actions create user -> find in DB through API"""
        create_user(api_client)

        list_resp = api_client.get("/users", params={"limit": 1, "skip": 0})
        assert_status(list_resp, 200)

        listing = UsersResponse.model_validate(list_resp.json())
        assert listing.users

        user_id = listing.users[0].id

        resp = api_client.get(f"/users/{user_id}")
        assert_status(resp, 200)

        u = User.model_validate(resp.json())
        assert u.id == user_id
        assert u.username


    def test_users_get_by_id_not_found_returns_404(self, api_client: httpx.Client) -> None:
        resp = api_client.get("/users/0")
        assert resp.status_code == 404


    def test_users_get_by_id_non_int_is_not_5xx(self, api_client: httpx.Client) -> None:
        resp = api_client.get("/users/abc")
        assert resp.status_code < 500


    def test_users_list_with_negative_limit_is_not_5xx(self, api_client: httpx.Client) -> None:
        resp = api_client.get("/users", params={"limit": -1, "skip": 0})
        assert resp.status_code < 500


    def test_users_list_with_non_int_skip_is_not_5xx(self, api_client: httpx.Client) -> None:
        resp = api_client.get("/users", params={"limit": 10, "skip": "abc"})
        assert resp.status_code < 500


class TestUsersPost:
    def test_users_add_creates_uniq_username(self, api_client: httpx.Client) -> None:
        created = create_user(api_client)
        assert created.username.startswith("user_")
