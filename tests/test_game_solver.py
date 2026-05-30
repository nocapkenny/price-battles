from app.core.game_solver import find_equilibrium

def test_equilibrium_exists():
    matrix = [
        [10, 20],
        [15, 5],
    ]

    result = find_equilibrium(matrix)

    assert result["equilibrium_found"] is True