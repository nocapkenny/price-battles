from fastapi import APIRouter
from app.models.requests import MatrixRequest, OptimizationRequest
from app.models.responses import MatrixResponse, OptimizationResponse
from app.services.price_service import solve_game_service, optimize_price_service

router = APIRouter()

@router.get("/health")
def health_check():
    return {"status": "ok", "service": "pricebattle"}

@router.get("/example")
def example_payload():
    return {
        "matrix_example": [[10, 20], [15, 5]],
        "optimization_example": {"cost": 800, "min_margin_pct": 20, "max_price": 1500}
    }

@router.post("/equilibrium", response_model=MatrixResponse)
def find_nash_equilibrium(request: MatrixRequest):
    return solve_game_service(request)

@router.post("/optimize", response_model=OptimizationResponse)
def optimize_margin_price(request: OptimizationRequest):
    return optimize_price_service(request)