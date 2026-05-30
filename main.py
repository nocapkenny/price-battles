import yaml
import argparse
from fastapi import FastAPI
from app.api.routes import router
from app.models.requests import MatrixRequest, OptimizationRequest
from app.services.price_service import solve_game_service, optimize_price_service

app = FastAPI(
    title="PriceBattle",
    description="Competitive pricing game simulator",
    version="1.0.0",
)

app.include_router(router, prefix='/api')

@app.get("/")
async def root():
    return {"message": "PriceBattle Simulator"}

def load_scenario(config_path: str) -> dict:
    """Загрузка сценария из YAML-файла."""
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def run_from_config(config_path: str, scenario_name: str = "scenario_typical"):
    """Запуск симуляции из конфигурационного файла."""
    config = load_scenario(config_path)
    scenario = config[scenario_name]
    
    print(f"\n{'='*60}")
    print(f"Сценарий: {scenario['game']['description']}")
    print(f"{'='*60}\n")
    
    # 1. Поиск равновесия
    matrix_req = MatrixRequest(matrix=scenario['game']['matrix'])
    game_result = solve_game_service(matrix_req)
    print("🎮 Результат игры:")
    print(f"   Равновесие найдено: {game_result.equilibrium_found}")
    if game_result.seller_a_strategy:
        print(f"   Стратегия A: {game_result.seller_a_strategy}")
        print(f"   Стратегия B: {game_result.seller_b_strategy}")
        print(f"   Ожидаемая прибыль: {game_result.expected_profit}")
    
    # 2. Оптимизация цены
    if 'optimization' in scenario:
        opt = scenario['optimization']
        opt_req = OptimizationRequest(
            cost=opt['cost'],
            min_margin_pct=opt['min_margin_pct'],
            max_price=opt['max_price']
        )
        opt_result = optimize_price_service(opt_req)
        print(f"\n💰 Оптимизация цены:")
        print(f"   Оптимальная цена: {opt_result.optimal_price}₽")
        print(f"   Прибыль с единицы: {opt_result.profit_per_unit}₽")
        print(f"   Фактическая маржа: {opt_result.margin_pct}%")
        print(f"   Статус: {opt_result.status}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PriceBattle Simulator")
    parser.add_argument(
        "--config", 
        type=str, 
        default="config/scenario.yaml",
        help="Путь к YAML-конфигурации"
    )
    parser.add_argument(
        "--scenario",
        type=str,
        default="scenario_typical",
        choices=["scenario_typical", "scenario_aggressive", 
                 "scenario_infeasible", "scenario_symmetric"],
        help="Имя сценария из конфигурации"
    )
    parser.add_argument(
        "--api",
        action="store_true",
        help="Запустить FastAPI сервер вместо CLI"
    )
    
    args = parser.parse_args()
    
    if args.api:
        import uvicorn
        uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
    else:
        run_from_config(args.config, args.scenario)
