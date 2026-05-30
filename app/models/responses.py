from pydantic import BaseModel

class MatrixResponse(BaseModel):
    equilibrium_found: bool
    seller_a_strategy: list[float] | None = None
    seller_b_strategy: list[float] | None = None
    expected_profit: float | None = None
    message: str = "Успешно"

class OptimizationResponse(BaseModel):
    optimal_price: float
    profit_per_unit: float
    margin_pct: float
    status: str = "optimal"
    message: str = "Оптимизация завершена успешно"