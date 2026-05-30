"""
Задача 3: Минимальное количество монет для размена
Дан набор номиналов монет и сумма S.
Найти минимальное количество монет для размена.
Если невозможно — вернуть -1.
"""


def min_coins(coins: list[int], amount: int) -> int:
    """Классический DP для размена монет. O(S * len(coins)) времени, O(S) памяти."""
    if amount == 0:
        return 0

    INF = float("inf")
    dp = [INF] * (amount + 1)
    dp[0] = 0

    for coin in coins:
        for s in range(coin, amount + 1):
            if dp[s - coin] + 1 < dp[s]:
                dp[s] = dp[s - coin] + 1

    return dp[amount] if dp[amount] != INF else -1


def test_min_coins():
    # Стандартные случаи
    assert min_coins([1, 5, 10, 25], 30) == 2   # 25 + 5
    assert min_coins([1, 2, 5], 11) == 3         # 5 + 5 + 1
    # Невозможно разменять
    assert min_coins([2], 3) == -1
    # Сумма = 0
    assert min_coins([1, 2, 5], 0) == 0
    # Одна монета точно равна сумме
    assert min_coins([1, 3, 4], 4) == 1
    # Нужно много мелких
    assert min_coins([1, 3, 4], 6) == 2          # 3 + 3
    # Нет монет вообще
    assert min_coins([], 5) == -1
    # Одна монета, не хватает
    assert min_coins([5], 3) == -1
    print("task3: all tests passed")


if __name__ == "__main__":
    test_min_coins()
    print(min_coins([1, 5, 10, 25], 30))
    print(min_coins([2], 3))
    print(min_coins([1, 2, 5], 11))
