# TaskFlow API

REST API сервис для управления списком задач с авторизацией.

## Функционал

### Задачи
- ✅ Создание задачи (title, description, status)
- ✅ Просмотр списка задач с фильтрацией по статусу
- ✅ Обновление задачи
- ✅ Удаление задачи
- ✅ Автоматическая дата создания

### Пользователи
- ✅ Регистрация пользователей
- ✅ Авторизация (JWT токены)
- ✅ Управление пользователями

### Технические особенности
- ✅ FastAPI с автоматической документацией Swagger
- ✅ SQLAlchemy ORM
- ✅ JWT авторизация
- ✅ Pydantic схемы валидации
- ✅ Unit-тесты
- ✅ Чистая архитектура проекта

## Установка и запуск

### 1. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 2. Запуск сервера
```bash
python main.py
```

Сервер будет доступен по адресу: http://localhost:8000

### 3. Документация API
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Использование API

### 1. Регистрация пользователя
```bash
curl -X POST "http://localhost:8000/api/v1/users/register" \
     -H "Content-Type: application/json" \
     -d '{"username": "testuser", "password": "password123"}'
```

### 2. Авторизация
```bash
curl -X POST "http://localhost:8000/api/v1/users/login" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=testuser&password=password123"
```

### 3. Создание задачи
```bash
curl -X POST "http://localhost:8000/api/v1/tasks/" \
     -H "Authorization: Bearer YOUR_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"title": "Новая задача", "description": "Описание задачи", "status": "pending"}'
```

### 4. Получение списка задач
```bash
curl -X GET "http://localhost:8000/api/v1/tasks/" \
     -H "Authorization: Bearer YOUR_TOKEN"
```

### 5. Фильтрация по статусу
```bash
curl -X GET "http://localhost:8000/api/v1/tasks/?status=pending" \
     -H "Authorization: Bearer YOUR_TOKEN"
```

## Статусы задач
- `pending` - ожидает выполнения
- `in_progress` - в процессе выполнения  
- `done` - выполнена

## Запуск тестов
```bash
pytest
```

## Структура проекта
```
TaskFlowAPI/
├── app/
│   ├── api/v1/endpoints/     # API endpoints
│   ├── core/                 # Конфигурация и безопасность
│   ├── db/                   # База данных и модели
│   ├── schemas/              # Pydantic схемы
│   ├── service/              # Бизнес-логика
│   └── app.py               # Основное приложение
├── tests/                    # Unit-тесты
├── main.py                  # Точка входа
└── requirements.txt         # Зависимости
```

## Переменные окружения
Создайте файл `.env` для настройки:
```
DATABASE_URL=sqlite:///./taskflow.db
SECRET_KEY=your-secret-key-here
ACCESS_TOKEN_EXPIRE_MINUTES=30
```
