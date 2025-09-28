import pytest
from fastapi.testclient import TestClient

def test_create_task(client: TestClient, test_user_data, test_task_data):
    """Тест создания задачи"""
    # Сначала создаем пользователя
    response = client.post("/api/v1/users/register", json=test_user_data)
    assert response.status_code == 201
    
    # Авторизуемся
    login_data = {
        "username": test_user_data["username"],
        "password": test_user_data["password"]
    }
    response = client.post("/api/v1/users/login", data=login_data)
    assert response.status_code == 200
    token = response.json()["access_token"]
    
    # Создаем задачу
    headers = {"Authorization": f"Bearer {token}"}
    response = client.post("/api/v1/tasks/", json=test_task_data, headers=headers)
    
    assert response.status_code == 201
    task = response.json()
    assert task["title"] == test_task_data["title"]
    assert task["description"] == test_task_data["description"]
    assert task["status"] == test_task_data["status"]
    assert "id" in task
    assert "created_at" in task

def test_get_tasks(client: TestClient, test_user_data, test_task_data):
    """Тест получения списка задач"""
    # Создаем пользователя
    response = client.post("/api/v1/users/register", json=test_user_data)
    assert response.status_code == 201
    
    # Авторизуемся
    login_data = {
        "username": test_user_data["username"],
        "password": test_user_data["password"]
    }
    response = client.post("/api/v1/users/login", data=login_data)
    token = response.json()["access_token"]
    
    # Создаем несколько задач
    headers = {"Authorization": f"Bearer {token}"}
    
    # Создаем первую задачу
    response = client.post("/api/v1/tasks/", json=test_task_data, headers=headers)
    assert response.status_code == 201
    
    # Создаем вторую задачу
    task_data_2 = {
        "title": "Second Task",
        "description": "Second test task",
        "status": "in_progress"
    }
    response = client.post("/api/v1/tasks/", json=task_data_2, headers=headers)
    assert response.status_code == 201
    
    # Получаем все задачи
    response = client.get("/api/v1/tasks/", headers=headers)
    assert response.status_code == 200
    tasks = response.json()
    assert len(tasks) == 2
    
    # Фильтруем по статусу
    response = client.get("/api/v1/tasks/?status=pending", headers=headers)
    assert response.status_code == 200
    pending_tasks = response.json()
    assert len(pending_tasks) == 1
    assert pending_tasks[0]["status"] == "pending"

def test_update_task(client: TestClient, test_user_data, test_task_data):
    """Тест обновления задачи"""
    # Создаем пользователя
    response = client.post("/api/v1/users/register", json=test_user_data)
    assert response.status_code == 201
    
    # Авторизуемся
    login_data = {
        "username": test_user_data["username"],
        "password": test_user_data["password"]
    }
    response = client.post("/api/v1/users/login", data=login_data)
    token = response.json()["access_token"]
    
    # Создаем задачу
    headers = {"Authorization": f"Bearer {token}"}
    response = client.post("/api/v1/tasks/", json=test_task_data, headers=headers)
    task_id = response.json()["id"]
    
    # Обновляем задачу
    update_data = {
        "title": "Updated Task Title",
        "status": "done"
    }
    response = client.put(f"/api/v1/tasks/{task_id}", json=update_data, headers=headers)
    assert response.status_code == 200
    
    updated_task = response.json()
    assert updated_task["title"] == "Updated Task Title"
    assert updated_task["status"] == "done"
    assert updated_task["description"] == test_task_data["description"]  # Не изменилось

def test_delete_task(client: TestClient, test_user_data, test_task_data):
    """Тест удаления задачи"""
    # Создаем пользователя
    response = client.post("/api/v1/users/register", json=test_user_data)
    assert response.status_code == 201
    
    # Авторизуемся
    login_data = {
        "username": test_user_data["username"],
        "password": test_user_data["password"]
    }
    response = client.post("/api/v1/users/login", data=login_data)
    token = response.json()["access_token"]
    
    # Создаем задачу
    headers = {"Authorization": f"Bearer {token}"}
    response = client.post("/api/v1/tasks/", json=test_task_data, headers=headers)
    task_id = response.json()["id"]
    
    # Удаляем задачу
    response = client.delete(f"/api/v1/tasks/{task_id}", headers=headers)
    assert response.status_code == 204
    
    # Проверяем, что задача удалена
    response = client.get(f"/api/v1/tasks/{task_id}", headers=headers)
    assert response.status_code == 404

def test_unauthorized_access(client: TestClient, test_task_data):
    """Тест доступа без авторизации"""
    # Пытаемся создать задачу без токена
    response = client.post("/api/v1/tasks/", json=test_task_data)
    assert response.status_code == 401
    
    # Пытаемся получить задачи без токена
    response = client.get("/api/v1/tasks/")
    assert response.status_code == 401
