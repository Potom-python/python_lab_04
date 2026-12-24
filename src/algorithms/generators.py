import random

from .sorting import merge_sort


def random_list(n: int, seed: int | None = None) -> list[int]:
    """Генератор списка рандомных элементов"""
    if not isinstance(n, int):
        raise TypeError('Количество должно быть целым числом')
    if n < 0:
        raise ValueError('Количество должно быть положительным')
    rand = random.Random(seed)
    s = [rand.randint(-10000, 10000) for _ in range(n)]
    return s


def sorted_list(n: int, seed: int | None = None) -> list[int]:
    """Сортированный список"""
    return merge_sort(random_list(n, seed))


def reversed_list(n: int, seed: int | None = None) -> list[int]:
    """Обратный список"""
    s = sorted_list(n, seed)
    s.reverse()
    return s


def almost_sorted_list(n: int, seed: int | None = None) -> list[int]:
    """Почти отсортированный список"""
    rand = random.Random(seed)
    s = sorted_list(n, seed)
    if n < 2:
        return s
    for _ in range(max(1, n // 10)):
        i, j = rand.sample(range(n), 2)
        s[i], s[j] = s[j], s[i]
    return s


def duplicates_list(n: int, seed: int | None = None) -> list[int]:
    """Генератор списка с дубликатами"""
    if not isinstance(n, int):
        raise TypeError('Количество должно быть целым числом')
    if n < 0:
        raise ValueError('Количество должно быть положительным')
    rand = random.Random(seed)
    up = max(1, min(10, n - 1))
    s = [rand.randint(1, up) for _ in range(n)]
    return s
