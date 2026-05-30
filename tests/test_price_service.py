import pytest
from unittest.mock import patch
from app.models.requests import MatrixRequest, OptimizationRequest
from app.services.price_service import solve_game_service, optimize_price_service

class TestPriceService:
    """Тесты бизнес-логики, изолированные от HTTP-слоя."""

    def test_solve_game_success(self, valid_matrix_payload):
        req = MatrixRequest(**valid_matrix_payload)
        res = solve_game_service(req)
        assert res.equilibrium_found is True
        assert res.message == "Равновесие Нэша найдено"

    def test_solve_game_handles_solver_error(self):
        """Сервис должен ловить ValueError из game_solver и возвращать структурированный ответ."""
        with patch("app.services.price_service.find_equilibrium") as mock_solver:
            mock_solver.side_effect = ValueError("Invalid matrix structure")
            req = MatrixRequest(matrix=[[1, 2], [3, 4]])
            res = solve_game_service(req)
            assert res.equilibrium_found is False
            assert "Ошибка валидации" in res.message

    def test_optimize_success(self, valid_opt_payload):
        req = OptimizationRequest(**valid_opt_payload)
        res = optimize_price_service(req)
        assert res.optimal_price == 1500.0
        assert res.margin_pct == pytest.approx(87.5, abs=0.1)
        assert res.status == "optimal"

    def test_optimize_infeasible(self):
        """Когда требуемая маржа выталкивает цену выше max_price."""
        req = OptimizationRequest(cost=1000, min_margin_pct=50, max_price=1200)
        res = optimize_price_service(req)
        assert res.status == "infeasible"
        assert "не нашёл допустимого решения" in res.message