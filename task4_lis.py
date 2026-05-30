"""
Задача 4: Наибольшая возрастающая подпоследовательность (LIS)
Дан массив целых чисел. Найти длину наибольшей строго возрастающей подпоследовательности.
"""


def length_of_lis(nums: list[int]) -> int:
    """Patience sorting бинарным поиском. O(n log n) времени, O(n) памяти."""
    import bisect

    if not nums:
        return 0

    tails = []  # tails[i] — минимальный хвост возрастающей подпоследовательности длины i+1

    for num in nums:
        pos = bisect.bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num

    return len(tails)


def test_length_of_lis():
    # Классический пример
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4  # [2, 3, 7, 18]
    # Возрастающий массив
    assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4              # [0, 1, 2, 3]
    # Все одинаковые
    assert length_of_lis([7, 7, 7, 7]) == 1
    # Пустой массив
    assert length_of_lis([]) == 0
    # Один элемент
    assert length_of_lis([42]) == 1
    # Строго убывающий
    assert length_of_lis([5, 4, 3, 2, 1]) == 1
    # Строго возрастающий
    assert length_of_lis([1, 2, 3, 4, 5]) == 5
    # С отрицательными числами
    assert length_of_lis([-2, -1, 0, 1]) == 4
    print("task4: all tests passed")


if __name__ == "__main__":
    test_length_of_lis()
    print(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]))
    print(length_of_lis([0, 1, 0, 3, 2, 3]))
    print(length_of_lis([7, 7, 7, 7]))
