from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

class TestApiEndpoints:
    """Интеграционные тесты FastAPI-маршрутов."""

    def test_health_check(self):
        response = client.get("/api/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"

    def test_equilibrium_valid(self, valid_matrix_payload):
        response = client.post("/api/equilibrium", json=valid_matrix_payload)
        assert response.status_code == 200
        data = response.json()
        assert data["equilibrium_found"] is True
        assert "seller_a_strategy" in data
        assert "expected_profit" in data

    def test_equilibrium_pydanctic_validation_error(self):
        """FastAPI автоматически возвращает 422 при нарушении схемы."""
        response = client.post("/api/equilibrium", json={"matrix": "invalid"})
        assert response.status_code == 422
        assert "detail" in response.json()

    def test_optimize_valid(self, valid_opt_payload):
        response = client.post("/api/optimize", json=valid_opt_payload)
        assert response.status_code == 200
        data = response.json()
        assert data["optimal_price"] > 0
        assert data["margin_pct"] >= 20.0

    def test_optimize_validation_error(self):
        """Pydantic gt=0/ge=0 срабатывает до входа в роут."""
        response = client.post("/api/optimize", json={"cost": -100, "min_margin_pct": 10})
        assert response.status_code == 422