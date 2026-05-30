from app.core.game_solver import find_equilibrium
from app.core.lp_solver import optimize_price_with_margin
from app.models.requests import MatrixRequest, OptimizationRequest
from app.models.responses import MatrixResponse, OptimizationResponse

def solve_game_service(req: MatrixRequest) -> MatrixResponse:
    try:
        result = find_equilibrium(req.matrix)
        return MatrixResponse(
            equilibrium_found=result["equilibrium_found"],
            seller_a_strategy=result["seller_a_strategy"],
            seller_b_strategy=result["seller_b_strategy"],
            expected_profit=result["expected_profit"],
            message="Равновесие Нэша найдено" if result["equilibrium_found"] else "Равновесие не найдено"
        )
    except ValueError as e:
        return MatrixResponse(equilibrium_found=False, message=f"Ошибка валидации: {e}")
    except Exception as e:
        return MatrixResponse(equilibrium_found=False, message=f"Внутренняя ошибка солвера: {e}")

def optimize_price_service(req: OptimizationRequest) -> OptimizationResponse:
    try:
        opt_price = optimize_price_with_margin(
            cost=req.cost, min_margin_pct=req.min_margin_pct, max_price=req.max_price
        )
        profit = opt_price - req.cost
        actual_margin = (profit / req.cost) * 100
        return OptimizationResponse(
            optimal_price=opt_price,
            profit_per_unit=round(profit, 2),
            margin_pct=round(actual_margin, 2),
            status="optimal",
            message="Цена оптимизирована с учётом маржи"
        )
    except RuntimeError as e:
        return OptimizationResponse(
            optimal_price=0.0, profit_per_unit=0.0, margin_pct=0.0,
            status="infeasible", message=f"Нет допустимого решения: {e}"
        )
    except ValueError as e:
        return OptimizationResponse(
            optimal_price=0.0, profit_per_unit=0.0, margin_pct=0.0,
            status="invalid_input", message=f"Ошибка входных данных: {e}"
        )