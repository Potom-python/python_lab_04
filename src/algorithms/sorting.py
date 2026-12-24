def bubble_sort(s: list[int | float]) -> list[int | float]:
    """Сортировка Пузыриком

    Работает на основе того, что после каждой итерации
    наибольший элемент всплывает наверх
    """
    if not isinstance(s, list):
        raise TypeError("s должен быть списком с числами")
    if not s:
        return []
    s_copy = s.copy()
    for i in range(len(s_copy) - 1):
        swapped = False
        for j in range(len(s_copy) - i - 1):
            if s_copy[j] > s_copy[j + 1]:
                s_copy[j], s_copy[j + 1] = s_copy[j + 1], s_copy[j]
                swapped = True
        if not swapped:
            break
    return s_copy


def merge(s1: list[int | float], s2: list[int | float]) -> list[int | float]:
    """Соединяет 2 списка в порядке возрастания"""
    if (not isinstance(s1, list)) or (not isinstance(s2, list)):
        raise TypeError("s1 и s2 должны быть списками с числами")
    cursor1 = 0
    cursor2 = 0
    s = []
    while cursor1 <= len(s1) - 1:
        while cursor2 <= len(s2) - 1:
            if s1[cursor1] <= s2[cursor2]:
                s.append(s1[cursor1])
                cursor1 += 1
                break
            else:
                s.append(s2[cursor2])
                cursor2 += 1
                break
        else:
            s.append(s1[cursor1])
            cursor1 += 1
    if cursor2 != len(s2):
        s.extend(s2[cursor2:])
    return s


def merge_sort(s: list[int | float]) -> list[int | float]:
    """Сортировка слиянием

    Рекурсивно разбивает список на равные отрезки и соединяет их
    """
    if not isinstance(s, list):
        raise TypeError("s должен быть списком с числами")
    if len(s) <= 1:
        return s.copy()
    middle = len(s) // 2
    s_left = s[:middle]
    s_right = s[middle:]
    return merge(merge_sort(s_left), merge_sort(s_right))