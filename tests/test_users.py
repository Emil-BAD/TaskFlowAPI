import pytest
from fastapi.testclient import TestClient

def test_register_user(client: TestClient, test_user_data):
    """Тест регистрации пользователя"""
    response = client.post("/api/v1/users/register", json=test_user_data)
    
    assert response.status_code == 201
    user = response.json()
    assert user["username"] == test_user_data["username"]
    assert "id" in user
    assert "created_at" in user
    assert "password" not in user  # Пароль не должен возвращаться

def test_register_duplicate_user(client: TestClient, test_user_data):
    """Тест регистрации дублирующегося пользователя"""
    # Создаем первого пользователя
    response = client.post("/api/v1/users/register", json=test_user_data)
    assert response.status_code == 201
    
    # Пытаемся создать пользователя с тем же именем
    response = client.post("/api/v1/users/register", json=test_user_data)
    assert response.status_code == 400
    assert "Username already registered" in response.json()["detail"]

def test_login_user(client: TestClient, test_user_data):
    """Тест авторизации пользователя"""
    # Создаем пользователя
    response = client.post("/api/v1/users/register", json=test_user_data)
    assert response.status_code == 201
    
    # Авторизуемся
    login_data = {
        "username": test_user_data["username"],
        "password": test_user_data["password"]
    }
    response = client.post("/api/v1/users/login", data=login_data)
    
    assert response.status_code == 200
    token_data = response.json()
    assert "access_token" in token_data
    assert token_data["token_type"] == "bearer"

def test_login_wrong_password(client: TestClient, test_user_data):
    """Тест авторизации с неправильным паролем"""
    # Создаем пользователя
    response = client.post("/api/v1/users/register", json=test_user_data)
    assert response.status_code == 201
    
    # Пытаемся авторизоваться с неправильным паролем
    login_data = {
        "username": test_user_data["username"],
        "password": "wrongpassword"
    }
    response = client.post("/api/v1/users/login", data=login_data)
    
    assert response.status_code == 401
    assert "Incorrect username or password" in response.json()["detail"]

def test_login_nonexistent_user(client: TestClient):
    """Тест авторизации несуществующего пользователя"""
    login_data = {
        "username": "nonexistent",
        "password": "password"
    }
    response = client.post("/api/v1/users/login", data=login_data)
    
    assert response.status_code == 401
    assert "Incorrect username or password" in response.json()["detail"]

def test_get_users(client: TestClient, test_user_data):
    """Тест получения списка пользователей"""
    # Создаем пользователя
    response = client.post("/api/v1/users/register", json=test_user_data)
    assert response.status_code == 201
    
    # Получаем список пользователей
    response = client.get("/api/v1/users/")
    assert response.status_code == 200
    users = response.json()
    assert len(users) == 1
    assert users[0]["username"] == test_user_data["username"]

def test_get_user_by_id(client: TestClient, test_user_data):
    """Тест получения пользователя по ID"""
    # Создаем пользователя
    response = client.post("/api/v1/users/register", json=test_user_data)
    user_id = response.json()["id"]
    
    # Получаем пользователя по ID
    response = client.get(f"/api/v1/users/{user_id}")
    assert response.status_code == 200
    user = response.json()
    assert user["id"] == user_id
    assert user["username"] == test_user_data["username"]

def test_get_nonexistent_user(client: TestClient):
    """Тест получения несуществующего пользователя"""
    response = client.get("/api/v1/users/999")
    assert response.status_code == 404
    assert "User not found" in response.json()["detail"]
