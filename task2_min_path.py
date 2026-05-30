"""
Задача 2: Минимальный путь в матрице
Дана матрица m×n с неотрицательными числами.
Из левого верхнего угла нужно дойти до правого нижнего,
двигаясь только вправо или вниз.
Найти минимальную сумму чисел на пути.
"""


def min_path_sum(matrix: list[list[int]]) -> int:
    """DP: dp[i][j] = matrix[i][j] + min(dp[i-1][j], dp[i][j-1]). O(m*n) времени и памяти."""
    if not matrix or not matrix[0]:
        return 0

    m, n = len(matrix), len(matrix[0])
    dp = [[0] * n for _ in range(m)]
    dp[0][0] = matrix[0][0]

    for j in range(1, n):
        dp[0][j] = dp[0][j - 1] + matrix[0][j]

    for i in range(1, m):
        dp[i][0] = dp[i - 1][0] + matrix[i][0]

    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = matrix[i][j] + min(dp[i - 1][j], dp[i][j - 1])

    return dp[m - 1][n - 1]


def test_min_path_sum():
    # Базовый пример 3x3
    assert min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    # Один элемент
    assert min_path_sum([[5]]) == 5
    # Одна строка
    assert min_path_sum([[1, 2, 3, 4]]) == 10
    # Один столбец
    assert min_path_sum([[1], [2], [3], [4]]) == 10
    # Все нули
    assert min_path_sum([[0, 0], [0, 0]]) == 0
    # Пустые данные
    assert min_path_sum([]) == 0
    assert min_path_sum([[]]) == 0
    # 2x2
    assert min_path_sum([[1, 2], [1, 1]]) == 3
    print("task2: all tests passed")


if __name__ == "__main__":
    test_min_path_sum()
    matrix = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1],
    ]
    print(f"Минимальная сумма пути: {min_path_sum(matrix)}")
