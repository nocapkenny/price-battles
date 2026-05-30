from pulp import LpProblem, LpMaximize, LpVariable, LpStatus, value

def optimize_price_with_margin(cost: float, min_margin_pct: float, max_price: float = 5000.0) -> float:
    """
    Линейная оптимизация цены при заданной минимальной марже.
    
    Аргументы:
        cost: себестоимость единицы товара
        min_margin_pct: требуемая минимальная наценка в %
        max_price: верхняя граница цены (рыночное ограничение)
        
    Возвращает:
        Оптимальную цену, максимизирующую прибыль при соблюдении ограничений
    """
    if cost <= 0:
        raise ValueError("Себестоимость должна быть положительной")
    if min_margin_pct < 0:
        raise ValueError("Минимальная маржа не может быть отрицательной")

    prob = LpProblem("PriceMarginOptimization", LpMaximize)
    price = LpVariable("price", lowBound=cost, upBound=max_price)

    # Ограничение: цена должна обеспечивать минимальную маржу
    prob += price >= cost * (1 + min_margin_pct / 100), "MinMarginConstraint"

    # Цель: максимизировать удельную прибыль (price - cost)
    prob += price - cost, "ProfitObjective"

    prob.solve()

    if LpStatus[prob.status] != "Optimal":
        raise RuntimeError("LP-солвер не нашёл допустимого решения. Проверьте ограничения.")

    return round(value(price), 2)