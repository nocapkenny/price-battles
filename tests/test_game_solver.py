import pytest
import numpy as np
from app.core.game_solver import find_equilibrium

class TestGameSolver:
    """Тесты для модуля поиска равновесия Нэша"""

    @pytest.mark.parametrize("matrix, description", [
        ([[10, 20], [15, 5]], "Смешанное равновесие"),
        ([[4, 2], [3, 5]], "Чистое равновесие (седловая точка)"),
        ([[2, 0], [0, 2]], "Симметричная нулевая игра"),
        ([[1, 2, 3], [4, 5, 6]], "Прямоугольная матрица (n x m)"),
    ])
    def test_equilibrium_found(self, matrix, description):
        """Проверка, что солвер находит равновесие для валидных матриц."""
        result = find_equilibrium(matrix)
        assert result["equilibrium_found"] is True

    def test_known_mixed_strategy_values(self):
        """Сверка с аналитическим решением для матрицы [[10, 20], [15, 5]].
        Аналитически: p_A = [0.5, 0.5], p_B = [0.75, 0.25], V = 12.5
        """
        result = find_equilibrium([[10, 20], [15, 5]])
        assert result["seller_a_strategy"] == pytest.approx([0.5, 0.5], abs=1e-4)
        assert result["seller_b_strategy"] == pytest.approx([0.75, 0.25], abs=1e-4)
        assert result["expected_profit"] == pytest.approx(12.5, abs=1e-2)

    def test_strategies_are_valid_distributions(self):
        """Проверка аксиом вероятности: суммы строк = 1, все элементы ≥ 0."""
        matrix = [[7, 3], [2, 8]]
        result = find_equilibrium(matrix)
        a = np.array(result["seller_a_strategy"])
        b = np.array(result["seller_b_strategy"])
        
        assert np.all(a >= -1e-9), "Отрицательные вероятности в стратегии A"
        assert np.all(b >= -1e-9), "Отрицательные вероятности в стратегии B"
        assert abs(np.sum(a) - 1.0) < 1e-6, "Сумма вероятностей A ≠ 1"
        assert abs(np.sum(b) - 1.0) < 1e-6, "Сумма вероятностей B ≠ 1"

    def test_payoff_consistency(self):
        """Динамическая проверка: ожидаемая прибыль = A^T @ Matrix @ B."""
        matrix = np.array([[5, 8], [12, 3]])
        result = find_equilibrium(matrix.tolist())
        a = np.array(result["seller_a_strategy"])
        b = np.array(result["seller_b_strategy"])
        
        calculated_payoff = float(a @ matrix @ b)
        assert abs(calculated_payoff - result["expected_profit"]) < 1e-4

    @pytest.mark.parametrize("invalid_matrix", [
        [],                     # Пустая матрица
        [[1, 2], [3]],          # "Рваная" матрица (разная длина строк)
        [["x", "y"], ["z", "w"]], # Нечисловые данные
        [[1, 2], 3, 4],         # Не список списков
    ])
    def test_validation_errors(self, invalid_matrix):
        """Проверка корректного выброса исключения при невалидных данных."""
        with pytest.raises(ValueError):
            find_equilibrium(invalid_matrix)