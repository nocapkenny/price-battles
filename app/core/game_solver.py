from typing import Any

import nashpy as nash
import numpy as np

from app.utils.validators import validate_matrix

def find_equilibrium(matrix: list[list[float]]) -> dict[str, Any]:
    """
    Поиск равновесия Нэша для матрицы выигрышей.
    """

    if not validate_matrix(matrix):
        raise ValueError("Неверный формат матрицы")

    payoff_matrix = np.array(matrix)

    A = np.array(payoff_matrix)
    B = -A

    game = nash.Game(A, B)

    equilibria = list(game.support_enumeration())

    if not equilibria:
        return {
            "equilibrium_found": False,
            "seller_a_strategy": None,
            "seller_b_strategy": None,
            "expected_profit": None,
        }
    
    seller_a, seller_b = equilibria[0]

    expected_profit = float(
        seller_a @ payoff_matrix @ seller_b
    )

    return {
        "equilibrium_found": True,
        "seller_a_strategy": seller_a.tolist(),
        "seller_b_strategy": seller_b.tolist(),
        "expected_profit": round(expected_profit, 2),
    }