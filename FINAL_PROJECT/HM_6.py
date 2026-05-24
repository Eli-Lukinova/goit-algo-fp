items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}


def greedy_algorithm(budget, items):
    result = {
        "selected_items": [],
        "total_calories": 0,
        "total_cost": 0
    }

    remaining = budget

    foods = [
        (name, info["cost"], info["calories"], info["calories"] / info["cost"])
        for name, info in items.items()
    ]

    foods.sort(key=lambda x: x[3], reverse=True)

    for name, cost, calories, _ in foods:
        if cost <= remaining:
            result["selected_items"].append(name)
            result["total_calories"] += calories
            result["total_cost"] += cost
            remaining -= cost

    result["remaining_budget"] = remaining
    return result


def dynamic_programming(budget, items):
    names = list(items.keys())
    costs = [items[n]["cost"] for n in names]
    calories = [items[n]["calories"] for n in names]

    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(budget + 1):
            if costs[i - 1] <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    dp[i - 1][w - costs[i - 1]] + calories[i - 1]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    w = budget
    selected_items = []

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected_items.append(names[i - 1])
            w -= costs[i - 1]

    selected_items.reverse()

    return {
        "selected_items": selected_items,
        "total_calories": dp[n][budget],
        "total_cost": sum(items[x]["cost"] for x in selected_items),
        "remaining_budget": budget - sum(items[x]["cost"] for x in selected_items)
    }


if __name__ == "__main__":
    test_budgets = [75, 100, 30]

    for budget in test_budgets:
        print("\n" + "=" * 50)
        print(f"Бюджет: {budget}")
        print("=" * 50)

        greedy_result = greedy_algorithm(budget, items)
        print("\nЖадібний алгоритм:")
        print(greedy_result)

        dp_result = dynamic_programming(budget, items)
        print("\nДинамічне програмування:")
        print(dp_result)

        print("\nРізниця в калоріях:",
              dp_result["total_calories"] - greedy_result["total_calories"])