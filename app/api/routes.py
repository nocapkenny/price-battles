from fastapi import APIRouter

router = APIRouter()

@router.get('/health')
def health_check():
    return {"status": "ok", "service": "pricebattle"}

@router.get('/example')
def example_payload():
    return {
        "matrix": [[10, 5], [3, 7]],
        "cost": 800,
        "min_margin_pct": 20
    }