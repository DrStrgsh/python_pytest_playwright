import httpx
import pytest

from tests.contracts.api.products import ProductsResponse
from tests.helpers.http import assert_status

pytestmark = [pytest.mark.api]


class TestProductsGet:
    def test_products_list_contract(self, api_client: httpx.Client) -> None:
        resp = api_client.get("/products")
        assert_status(resp, 200)

        data = ProductsResponse.model_validate(resp.json())
        assert data.total >= 1
        assert data.limit >= 1
        assert len(data.products) >= 1

        p0 = data.products[0]
        assert p0.id > 0
        assert p0.title
        assert p0.price >= 0


    def test_products_search_filters_results(self, api_client: httpx.Client) -> None:
        q = "phone"
        resp = api_client.get("/products/search", params={"q": q})
        assert_status(resp, 200)

        data = ProductsResponse.model_validate(resp.json())
        assert data.total >= 1
        assert any(q.lower() in p.title.lower() for p in data.products)


    def test_products_pagination_limit_and_skip(self, api_client: httpx.Client) -> None:
        limit = 5
        skip = 10
        resp = api_client.get("/products", params={"limit": limit, "skip": skip})
        assert_status(resp, 200)

        data = ProductsResponse.model_validate(resp.json())
        assert data.limit == limit
        assert data.skip == skip
        assert len(data.products) <= limit


    def test_products_pagination_adjacent_pages_have_no_overlap(self, api_client: httpx.Client) -> None:
        limit = 10
        resp1 = api_client.get("/products", params={"limit": limit, "skip": 0})
        assert_status(resp1, 200)

        page1 = ProductsResponse.model_validate(resp1.json())
        resp2 = api_client.get("/products", params={"limit": limit, "skip": limit})
        assert_status(resp2, 200)

        page2 = ProductsResponse.model_validate(resp2.json())
        ids1 = {p.id for p in page1.products}
        ids2 = {p.id for p in page2.products}
        assert ids1.isdisjoint(ids2)


    def test_products_search_uncommon_query_is_safe(self, api_client: httpx.Client) -> None:
        q = "zzzzzzzzzzzz"
        resp = api_client.get("/products/search", params={"q": q})
        assert_status(resp, 200)

        data = ProductsResponse.model_validate(resp.json())
        assert data.total >= 0
        assert data.limit >= 0
        assert data.skip >= 0
        assert len(data.products) <= data.limit if data.limit else True

        if data.products:
            assert any(q.lower() in p.title.lower() for p in data.products)


    def test_products_get_by_id_not_found_returns_404(self, api_client: httpx.Client) -> None:
        resp = api_client.get("/products/0")
        assert resp.status_code == 404


    def test_products_list_with_negative_limit_is_not_5xx(self, api_client: httpx.Client) -> None:
        resp = api_client.get("/products", params={"limit": -1, "skip": 0})
        assert resp.status_code < 500


    def test_products_list_with_non_int_limit_is_not_5xx(self, api_client: httpx.Client) -> None:
        resp = api_client.get("/products", params={"limit": "abc", "skip": 0})
        assert resp.status_code < 500


    def test_products_search_with_empty_query_is_not_5xx(self, api_client: httpx.Client) -> None:
        resp = api_client.get("/products/search", params={"q": ""})
        assert resp.status_code < 500
