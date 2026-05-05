from fastapi import FastAPI

from apps.api.routes.health import router as health_router
from apps.api.routes.project import router as project_router
from apps.api.routes.events import router as events_router

app = FastAPI(
    title="Cathedral API",
    version="0.1.0",
)

app.include_router(health_router)
app.include_router(project_router)
app.include_router(events_router)