from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.db.base import Base
from app.db.session import engine
from app.routers.assistant import router as assistant_router
from app.routers.calendar import router as calendar_router
from app.routers.health import router as health_router
from app.routers.items import router as items_router
from app.routers.webhooks import router as webhooks_router

settings = get_settings()
app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)


app.include_router(health_router)
app.include_router(items_router)
app.include_router(assistant_router)
app.include_router(webhooks_router)
app.include_router(calendar_router)
