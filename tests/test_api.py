from fastapi.testclient import TestClient
from resource_catalog_service.main import app

client = TestClient(app)


def test_health_ok():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}
    assert "X-Request-Id" in r.headers


def test_create_list_get_update_delete_flow():
    # Create
    r = client.post(
        "/catalog/v1/resources",
        json={"name": "Server A", "resource_type": "compute"},
    )
    assert r.status_code == 201
    body = r.json()
    assert "data" in body
    rid = body["data"]["id"]
    assert body["data"]["name"] == "Server A"
    assert body["data"]["resource_type"] == "compute"
    assert "created_at" in body["data"]
    assert "updated_at" in body["data"]
    assert "X-Request-Id" in r.headers

    # List (should include at least 1 item)
    r = client.get("/catalog/v1/resources?_page=1&_items_per_page=10")
    assert r.status_code == 200
    body = r.json()
    assert "page" in body
    assert "items" in body
    assert body["page"]["current_page"] == 1
    assert body["page"]["items_per_page"] == 10
    assert any(item["id"] == rid for item in body["items"])
    assert "X-Request-Id" in r.headers

    # Get one
    r = client.get(f"/catalog/v1/resources/{rid}")
    assert r.status_code == 200
    assert r.json()["data"]["id"] == rid
    assert "X-Request-Id" in r.headers

    # Update (PATCH)
    r = client.patch(f"/catalog/v1/resources/{rid}", json={"name": "Server B"})
    assert r.status_code == 200
    assert r.json()["data"]["name"] == "Server B"
    assert "X-Request-Id" in r.headers

    # Delete
    r = client.delete(f"/catalog/v1/resources/{rid}")
    assert r.status_code == 204
    assert "X-Request-Id" in r.headers

    # Get after delete => 404
    r = client.get(f"/catalog/v1/resources/{rid}")
    assert r.status_code == 404
    assert "detail" in r.json()
    assert "error" in r.json()["detail"]
    assert r.json()["detail"]["error"]["code"] == "RESOURCE_NOT_FOUND"
    assert "X-Request-Id" in r.headers


def test_invalid_pagination_returns_400():
    r = client.get("/catalog/v1/resources?_page=0&_items_per_page=10")
    assert r.status_code == 400
    assert "detail" in r.json()
    assert "error" in r.json()["detail"]
    assert r.json()["detail"]["error"]["code"] == "INVALID_PAGINATION"
    assert "X-Request-Id" in r.headers