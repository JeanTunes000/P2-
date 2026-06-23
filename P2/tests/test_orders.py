from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_order():
    response = client.post("/orders", json={
        "customer_name": "Jean",
        "product_name": "Teclado",
        "quantity": 1
    })

    assert response.status_code == 200


def test_list_orders():
    response = client.get("/orders")
    assert response.status_code == 200