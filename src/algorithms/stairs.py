def stairs_recursive(n: int) -> int:
    """Решение задачи про лестницы рекурсивно"""
    if not isinstance(n, int):
        raise TypeError("Число должно быть целым")
    if n < 0:
        raise ValueError("Число должно быть неотрицательно")
    if (n == 0) or (n == 1):
        return 1
    return stairs_recursive(n - 1) + stairs_recursive(n - 2)


def stairs_iteration(n: int) -> int:
    """Решение задачи про лестницы методом итераций"""
    if not isinstance(n, int):
        raise TypeError("Число должно быть целым")
    if n < 0:
        raise ValueError("Число должно быть неотрицательно")
    a = 1
    b = 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b