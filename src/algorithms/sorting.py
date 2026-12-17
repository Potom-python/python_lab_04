def bubble_sort(s: list[int]) -> list[int]:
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