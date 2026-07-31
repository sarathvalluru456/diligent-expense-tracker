import os
import sys
import json

sys.path.append(os.path.abspath("."))

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def setup_function():
    """Reset expenses.json before each test."""
    with open("expenses.json", "w") as f:
        json.dump([], f)


def test_add_expense():
    response = client.post(
        "/expenses",
        json={
            "title": "Pizza",
            "amount": 350,
            "category": "Food",
            "date": "2026-07-31"
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Pizza"
    assert data["amount"] == 350
    assert data["category"] == "Food"
    assert "id" in data


def test_get_all_expenses():
    client.post(
        "/expenses",
        json={
            "title": "Coffee",
            "amount": 120,
            "category": "Food",
            "date": "2026-07-31"
        },
    )

    response = client.get("/expenses")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_filter_by_category():
    client.post(
        "/expenses",
        json={
            "title": "Pizza",
            "amount": 350,
            "category": "Food",
            "date": "2026-07-31"
        },
    )

    client.post(
        "/expenses",
        json={
            "title": "Bus",
            "amount": 50,
            "category": "Transport",
            "date": "2026-07-31"
        },
    )

    response = client.get("/expenses?category=Food")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["category"] == "Food"


def test_summary():
    client.post(
        "/expenses",
        json={
            "title": "Pizza",
            "amount": 350,
            "category": "Food",
            "date": "2026-07-31"
        },
    )

    client.post(
        "/expenses",
        json={
            "title": "Bus",
            "amount": 150,
            "category": "Transport",
            "date": "2026-07-31"
        },
    )

    response = client.get("/expenses/summary")

    assert response.status_code == 200

    data = response.json()

    assert data["overall_total"] == 500
    assert data["by_category"]["Food"] == 350
    assert data["by_category"]["Transport"] == 150


def test_delete_expense():
    response = client.post(
        "/expenses",
        json={
            "title": "Movie",
            "amount": 500,
            "category": "Entertainment",
            "date": "2026-07-31"
        },
    )

    expense_id = response.json()["id"]

    delete_response = client.delete(f"/expenses/{expense_id}")

    assert delete_response.status_code == 200

    response = client.get("/expenses")

    assert len(response.json()) == 0