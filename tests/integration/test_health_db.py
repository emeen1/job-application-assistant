import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.mark.integration
def test_health_with_real_database() -> None:
    # The context manager runs the lifespan, so the real settings are loaded too.
    with TestClient(create_app()) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}
