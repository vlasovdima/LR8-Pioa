"""
Задача 1: Лягушка на камнях
Лягушка стоит на камне 1 и хочет добраться до камня n.
За один прыжок она может перепрыгнуть на 1, 2 или 3 камня вперёд.
Сколько различных маршрутов у нее есть?
"""


def count_routes(n: int) -> int:
    """O(n) по времени, O(1) по памяти — через скользящее окно."""
    if n <= 0:
        return 0
    if n == 1:
        return 1
    if n == 2:
        return 2  # 1+1 или 2
    if n == 3:
        return 4  # 1+1+1, 1+2, 2+1, 3

    a, b, c = 1, 2, 4  # способы попасть на камни 1, 2, 3
    for _ in range(4, n + 1):
        a, b, c = b, c, a + b + c
    return c


def test_count_routes():
    assert count_routes(0) == 0
    assert count_routes(1) == 1
    assert count_routes(2) == 2
    assert count_routes(3) == 4
    assert count_routes(4) == 7
    assert count_routes(5) == 13
    assert count_routes(6) == 24
    assert count_routes(7) == 44
    print("task1: all tests passed")


if __name__ == "__main__":
    test_count_routes()
    for n in range(1, 8):
        print(f"n={n}: {count_routes(n)} маршрутов")
