import pytest
from fastapi.testclient import TestClient
from main import app

@pytest.fixture(scope="module")
def client():
    """Инстанс тестового клиента FastAPI."""
    return TestClient(app)

@pytest.fixture
def valid_matrix_payload():
    return {"matrix": [[10, 20], [15, 5]]}

@pytest.fixture
def valid_opt_payload():
    return {"cost": 800, "min_margin_pct": 20, "max_price": 1500}