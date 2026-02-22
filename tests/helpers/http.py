import httpx


class ApiTestError(AssertionError):
    pass


def assert_status(resp: httpx.Response, expected: int) -> None:
    if resp.status_code != expected:
        raise ApiTestError(
            f"Unexpected status {resp.status_code} (expected {expected})\n"
            f"URL: {resp.request.method} {resp.request.url}\n"
            f"Body (trancated): {resp.text[:1000]}"
        )
