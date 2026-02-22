import time
from typing import Any

import httpx

from tests.contracts.api.users import CreateUser
from tests.helpers.http import assert_status


def unique_username(prefix: str = "user") -> str:
    return f"{prefix}_{time.time_ns()}"


def build_create_user_payload(
    *,
    username: str | None = None,
    fisrt_name: str = "Test",
    last_name: str = "User",
    age: int = 30,
) -> dict[str, Any]:
    return {"firstName": fisrt_name, "lastName": last_name, "age": age, "username": username or unique_username()}


def create_user(client: httpx.Client, **overrides: Any) -> CreateUser:
    payload = build_create_user_payload(
        username=overrides.get("username"),
        fisrt_name=overrides.get("first_name", "Test"),
        last_name=overrides.get("last_name", "User"),
        age=overrides.get("age", 30),
    )

    resp = client.post("/users/add", json=payload)
    assert_status(resp, 201)

    user = CreateUser.model_validate(resp.json())
    assert user.id > 0
    assert user.username == payload["username"]

    return user
