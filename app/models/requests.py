from pydantic import BaseModel, Field

class MatrixRequest(BaseModel):
    matrix: list[list[float]] = Field(
        ...,
        description="Платёжная матрица игры (список списков чисел)"
    )

class OptimizationRequest(BaseModel):
    cost: float = Field(..., gt=0, description='Себестоимость товара (>0)')
    min_margin_pct: float = Field(..., ge=0, description="Минимальная требуемая маржа в % (>=0)")
    max_price: float = Field(5000.0, gt=0, description="Верхняя рыночная граница цены")