import requests
import json

BASE_URL = "http://localhost:8000/api"

def run_scenario(name, endpoint, payload):
    print(f"\n{'='*60}")
    print(f"📋 Сценарий: {name}")
    print(f"{'='*60}")
    print(f"Запрос: {json.dumps(payload, indent=2)}")
    
    response = requests.post(f"{BASE_URL}/{endpoint}", json=payload)
    print(f"\nОтвет ({response.status_code}):")
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))

if __name__ == "__main__":
    # Сценарий 1
    run_scenario("Штатный", "equilibrium", {"matrix": [[10, 20], [15, 5]]})
    run_scenario("Штатный", "optimize", {"cost": 800, "min_margin_pct": 20, "max_price": 1500})
    
    # Сценарий 2
    run_scenario("Пограничный (конфликт)", "optimize", {"cost": 1000, "min_margin_pct": 50, "max_price": 1200})
    
    # Сценарий 3
    run_scenario("Стрессовый (4x4)", "equilibrium", {
        "matrix": [[5, 8, 12, 3], [10, 6, 9, 7], [2, 11, 4, 8], [9, 3, 6, 10]]
    })
    
    print(f"\n{'='*60}")
    print("✅ Все сценарии выполнены")