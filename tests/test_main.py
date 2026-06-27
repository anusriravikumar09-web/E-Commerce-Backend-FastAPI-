from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_products():
    response = client.get("/products")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


def test_create_and_fetch_product():
    response = client.post(
        "/products",
        json={"name": "Mouse", "price": 29.99, "category": "Accessories"},
    )
    assert response.status_code == 201
    payload = response.json()
    assert payload["name"] == "Mouse"
    assert payload["price"] == 29.99

    get_response = client.get(f"/products/{payload['id']}")
    assert get_response.status_code == 200
    assert get_response.json()["name"] == "Mouse"


def test_update_and_delete_product():
    create_response = client.post(
        "/products",
        json={"name": "Keyboard", "price": 49.99, "category": "Accessories"},
    )
    product_id = create_response.json()["id"]

    update_response = client.put(
        f"/products/{product_id}",
        json={"name": "Mechanical Keyboard", "price": 89.99, "category": "Accessories"},
    )
    assert update_response.status_code == 200
    assert update_response.json()["name"] == "Mechanical Keyboard"

    delete_response = client.delete(f"/products/{product_id}")
    assert delete_response.status_code == 200
    assert delete_response.json()["detail"] == "Product deleted"

    missing_response = client.get(f"/products/{product_id}")
    assert missing_response.status_code == 404
