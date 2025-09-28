import uvicorn
from app.app import app
from app.db.database import create_tables

if __name__ == "__main__":
    # Создаем таблицы при запуске
    create_tables()
    
    # Запускаем сервер
    uvicorn.run(
        "app.app:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
