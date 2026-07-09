import pytest
from app import app
from database import db
from models import Inventory


@pytest.fixture
def client():

    app.config["TESTING"] = True

    with app.test_client() as client:

        with app.app_context():
            db.drop_all()
            db.create_all()

        yield client


def test_get_inventory(client):

    response = client.get("/inventory")

    assert response.status_code == 200

    assert response.get_json() == []


def test_add_item(client):

    response = client.post(
        "/inventory",
        json={
            "name": "Milk",
            "barcode": "12345",
            "quantity": 10,
            "price": 120,
            "category": "Dairy"
        }
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["name"] == "Milk"


def test_delete_item(client):

    client.post(
        "/inventory",
        json={
            "name": "Milk",
            "barcode": "12345",
            "quantity": 10,
            "price": 120,
            "category": "Dairy"
        }
    )

    response = client.delete("/inventory/1")

    assert response.status_code == 200