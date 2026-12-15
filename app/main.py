from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import health
from app.core.config import get_settings


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Load settings at startup, so a missing DATABASE_URL stops the server immediately."""
    get_settings()
    yield


def create_app() -> FastAPI:
    app = FastAPI(title="Job Application Assistant", lifespan=lifespan)
    app.include_router(health.router)
    return app
