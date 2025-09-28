from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.endpoints import tasks, user
from app.core.config import settings

app = FastAPI(
    title="TaskFlow API",
    description="REST API для управления списком задач",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(tasks.router, prefix="/api/v1/tasks", tags=["tasks"])
app.include_router(user.router, prefix="/api/v1/users", tags=["users"])

@app.get("/")
async def root():
    return {"message": "TaskFlow API - REST API для управления задачами"}
