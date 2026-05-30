from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="PriceBattle",
    description="Competitive pricing game simulator",
    version="1.0.0",
)

app.include_router(router, prefix='/api')

@app.get('/')
def root():
    return {'message': 'PriceBattle API is running'}
