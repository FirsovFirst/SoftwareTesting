"""
ЛР №5: Автотесты REST API (jsonplaceholder.typicode.com).
Повторяет логику тестов из Postman: GET пользователя, POST (создать), PUT (обновить).
Запуск: pytest tests/test_api_jsonplaceholder.py -v
"""

import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


# ---------- GET: получить пользователя ----------
def test_get_user_status_code():
    """GET /users/1 — статус 200."""
    r = requests.get(f"{BASE_URL}/users/1")
    assert r.status_code == 200


def test_get_user_response_is_json():
    """GET /users/1 — ответ в формате JSON."""
    r = requests.get(f"{BASE_URL}/users/1")
    assert r.headers.get("Content-Type", "").startswith("application/json")
    data = r.json()
    assert isinstance(data, dict)


def test_get_user_structure():
    """GET /users/1 — структура JSON: id, name, username, email и др."""
    r = requests.get(f"{BASE_URL}/users/1")
    data = r.json()
    for key in ("id", "name", "username", "email"):
        assert key in data, f"Ожидалось поле '{key}' в ответе"
    assert isinstance(data["id"], int)
    assert isinstance(data["name"], str)
    assert isinstance(data["email"], str)


def test_get_user_values():
    """GET /users/1 — значения полей (id=1, имя не пустое)."""
    r = requests.get(f"{BASE_URL}/users/1")
    data = r.json()
    assert data["id"] == 1
    assert len(data["name"]) > 0
    assert "@" in data["email"]


# ---------- POST: создать пользователя ----------
def test_post_user_status_code():
    """POST /users — статус 201 Created."""
    payload = {
        "name": "Test User",
        "username": "testuser",
        "email": "test@example.com",
    }
    r = requests.post(f"{BASE_URL}/users", json=payload)
    assert r.status_code == 201


def test_post_user_response_structure():
    """POST /users — в ответе есть id и переданные поля."""
    payload = {
        "name": "New User",
        "username": "newuser",
        "email": "new@example.com",
    }
    r = requests.post(f"{BASE_URL}/users", json=payload)
    data = r.json()
    assert "id" in data
    assert data.get("name") == payload["name"]
    assert data.get("username") == payload["username"]
    assert data.get("email") == payload["email"]


def test_post_user_id_returned():
    """POST /users — сервер возвращает присвоенный id."""
    payload = {"name": "X", "username": "x", "email": "x@x.com"}
    r = requests.post(f"{BASE_URL}/users", json=payload)
    data = r.json()
    assert isinstance(data["id"], int)
    assert data["id"] >= 1


# ---------- PUT: обновить пользователя ----------
def test_put_user_status_code():
    """PUT /users/1 — статус 200 OK."""
    payload = {
        "id": 1,
        "name": "Updated Name",
        "username": "updated",
        "email": "updated@example.com",
    }
    r = requests.put(f"{BASE_URL}/users/1", json=payload)
    assert r.status_code == 200


def test_put_user_response_structure():
    """PUT /users/1 — структура JSON и наличие полей."""
    payload = {
        "id": 1,
        "name": "Updated User",
        "username": "updateduser",
        "email": "updated@example.com",
    }
    r = requests.put(f"{BASE_URL}/users/1", json=payload)
    data = r.json()
    for key in ("id", "name", "username", "email"):
        assert key in data
    assert data["id"] == 1


def test_put_user_values():
    """PUT /users/1 — в ответе отражены переданные значения."""
    payload = {
        "id": 1,
        "name": "Put Test Name",
        "username": "putuser",
        "email": "put@test.com",
    }
    r = requests.put(f"{BASE_URL}/users/1", json=payload)
    data = r.json()
    assert data.get("name") == payload["name"]
    assert data.get("email") == payload["email"]
