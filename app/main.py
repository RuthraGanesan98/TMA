from fastapi import FastAPI
from app.routers.user import router as user_router
from app.routers.project import router as project_router
from app.routers.tasks import router as task_router
from app.routers.role import router as role_router
from app.routers.comments import router as comments_router
from app.routers.permission import router as permission_router
from app.routers.rolepermission import router as rolepermission_router


app = FastAPI(title="TMA", description="Task Manager Application")

app.include_router(user_router)
app.include_router(project_router)
app.include_router(task_router)
app.include_router(role_router)
app.include_router(comments_router)
app.include_router(permission_router)
app.include_router(rolepermission_router)