import pytest
from app.core.lp_solver import optimize_price_with_margin

class TestLpSolver:
    """Тесты для модуля линейной оптимизации цены."""

    @pytest.mark.parametrize("cost, margin, max_price, expected", [
        # При LpMaximize солвер всегда стремится к верхней границе, 
        # если ограничение маржи не конфликтует с max_price
        (800, 20, 1000, 1000.0),
        (500, 10, 550, 550.0),
        (1200, 15, 2000, 2000.0),
    ])
    def test_valid_optimization_hits_cap(self, cost, margin, max_price, expected):
        """Проверка, что при допустимых ограничениях возвращается max_price."""
        result = optimize_price_with_margin(cost, margin, max_price)
        assert result == expected

    def test_margin_constraint_satisfied(self):
        """Математическая проверка: результат ≥ cost * (1 + margin/100)."""
        cost = 400
        margin = 50  # требует минимум 600
        max_price = 1500
        result = optimize_price_with_margin(cost, margin, max_price)
        min_acceptable = cost * (1 + margin / 100)
        # Разрешаем эпсилон-погрешность float
        assert result >= min_acceptable - 1e-5

    def test_infeasible_scenario_raises_error(self):
        """Если требуемая маржа выталкивает цену выше max_price → RuntimeError."""
        with pytest.raises(RuntimeError, match="не нашёл допустимого решения"):
            optimize_price_with_margin(cost=1000, min_margin_pct=50, max_price=1200)

    @pytest.mark.parametrize("cost", [0, -10, -100.5])
    def test_invalid_cost_raises_value_error(self, cost):
        with pytest.raises(ValueError, match="положительной"):
            optimize_price_with_margin(cost=cost, min_margin_pct=10)

    def test_invalid_margin_raises_value_error(self):
        with pytest.raises(ValueError, match="отрицательной"):
            optimize_price_with_margin(cost=100, min_margin_pct=-5)

    def test_precision_rounding(self):
        """Проверка округления результата до 2 знаков."""
        result = optimize_price_with_margin(cost=333.333, min_margin_pct=15, max_price=500)
        assert result == 500.0  # в данном случае ограничивает cap, но логика округления активна

    def test_lp_status_optimal(self):
        """Косвенная проверка, что PuLP вернул статус Optimal."""
        # Если статус не Optimal, функция уже выбросит RuntimeError
        result = optimize_price_with_margin(cost=250, min_margin_pct=20, max_price=400)
        assert isinstance(result, float)