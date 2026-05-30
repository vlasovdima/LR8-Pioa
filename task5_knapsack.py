"""
Задача 5: Задача о рюкзаке 0/1
Есть n предметов с весами w[i] и ценностями v[i], и рюкзак вместимости W.
Каждый предмет можно взять не более одного раза.
Экипируйте рюкзак так, чтобы его ценность была наибольшей.
"""


def knapsack(weights: list[int], values: list[int], capacity: int) -> int:
    """Классический DP 0/1 рюкзак. O(n * W) времени, O(W) памяти."""
    n = len(weights)
    dp = [0] * (capacity + 1)

    for i in range(n):
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])

    return dp[capacity]


def test_knapsack():
    # Базовый пример
    assert knapsack([2, 3, 4, 5], [3, 4, 5, 6], 8) == 10
    # Вместимость 0 — ничего не взять
    assert knapsack([1, 2, 3], [10, 20, 30], 0) == 0
    # Один предмет помещается
    assert knapsack([5], [10], 5) == 10
    # Один предмет НЕ помещается
    assert knapsack([5], [10], 4) == 0
    # Все предметы помещаются
    assert knapsack([1, 1, 1], [10, 20, 30], 10) == 60
    # Нет предметов
    assert knapsack([], [], 10) == 0
    # Оптимум — не брать самый тяжёлый
    assert knapsack([1, 3, 4], [15, 40, 50], 4) == 55  # предметы 0+1: 15+40=55 > 50
    print("task5: all tests passed")


if __name__ == "__main__":
    test_knapsack()
    weights = [2, 3, 4, 999]
    values  = [3, 4, 99, 6]
    capacity = 8
    print(f"Максимальная ценность: {knapsack(weights, values, capacity)}")
