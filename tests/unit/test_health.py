from unittest.mock import Mock

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

from app.db.session import get_session
from app.main import create_app


@pytest.fixture
def session() -> Mock:
    return Mock(spec=Session)


@pytest.fixture
def client(session: Mock) -> TestClient:
    app = create_app()
    app.dependency_overrides[get_session] = lambda: session
    # Not used as a context manager: the lifespan does not run, so no DATABASE_URL is needed.
    return TestClient(app)


def test_health_returns_200_when_database_answers(client: TestClient, session: Mock) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}
    assert str(session.execute.call_args.args[0]) == "SELECT 1"


def test_health_returns_503_when_database_is_unavailable(client: TestClient, session: Mock) -> None:
    session.execute.side_effect = OperationalError("SELECT 1", {}, Exception("connection refused"))

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json() == {"status": "error", "database": "unavailable"}
