from collections.abc import Iterator
from functools import lru_cache

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session

from app.core.config import get_settings

CONNECT_TIMEOUT_SECONDS = 3


@lru_cache
def get_engine() -> Engine:
    """Create the engine on first use, so importing the app needs no database settings."""
    return create_engine(
        get_settings().database_url,
        # Replace pooled connections that died, e.g. after a database restart.
        pool_pre_ping=True,
        connect_args={"connect_timeout": CONNECT_TIMEOUT_SECONDS},
    )


def get_session() -> Iterator[Session]:
    """FastAPI dependency: one session per request, always closed afterwards."""
    with Session(get_engine()) as session:
        yield session
