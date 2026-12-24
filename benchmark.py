import csv
import os
from time import perf_counter

from src.algorithms.generators import random_list, sorted_list, reversed_list, almost_sorted_list, duplicates_list
from src.algorithms.sorting import bubble_sort, merge_sort


def sr_time(f, s: list[int], repeat: int = 5) -> float:
    """Возвращает среднее время сортировки в миллисекундах."""
    times = []
    if repeat <= 0:
        raise ValueError('Количество повторений должно быть положительным')
    for _ in range(repeat):
        s_copy = s.copy()
        start = perf_counter()
        f(s_copy)
        end = perf_counter()
        times.append((end - start) * 1000)

    return sum(times) / len(times)


def run_benchmark() -> dict[tuple[str, int], tuple[float, float]]:
    """Измеряет среднее время работы обеих сортировок на одинаковых данных"""
    generators = {
        'Случайный': random_list,
        'Отсортированный': sorted_list,
        'Обратный': reversed_list,
        'Почти отсортированный': almost_sorted_list,
        'С дубликатами': duplicates_list
    }
    results = {}
    for name, generator in generators.items():
        for n in [100, 1000, 10000]:
            print(name, n)
            s = generator(n, seed=67)
            bubble = sr_time(bubble_sort, s)
            merge = sr_time(merge_sort, s)
            results[(name, n)] = (bubble, merge)
    return results


def save_report(results: dict[tuple[str, int], tuple[float, float]]) -> None:
    """Сохраняет среднее время обеих сортировок в CSV-файл."""
    path = os.path.join(os.path.dirname(__file__), 'benchmark_results.csv')
    with open(path, 'w', encoding='utf-8-sig', newline='') as file:
        writer = csv.writer(file, delimiter=';')
        writer.writerow(['Тип списка', 'Размер', 'Bubble Sort (мс)', 'Merge Sort (мс)'])
        for (name, n), (bubble, merge) in results.items():
            writer.writerow([name, n, f'{bubble:.4f}', f'{merge:.4f}'])


if __name__ == '__main__':
    save_report(run_benchmark())
