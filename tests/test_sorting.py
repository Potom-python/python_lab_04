import random

import pytest

from algorithms.sorting import bubble_sort, merge, merge_sort


@pytest.mark.parametrize('f', [bubble_sort, merge_sort])
@pytest.mark.parametrize('s, answer', [
    ([], []),
    ([5], [5]),
    ([1, 2, 3], [1, 2, 3]),
    ([4, 3, 2, 1], [1, 2, 3, 4]),
    ([3, 1, 3, 2, 1], [1, 1, 2, 3, 3]),
    ([-2, 0, -5, 3], [-5, -2, 0, 3]),
    ([1.5, 1, -0.5], [-0.5, 1, 1.5])
])
def test_sorting_correct_answer(f, s, answer):
    """Проверяет, что сортировка возвращает новый отсортированный список и сохраняет исходный"""
    original = s.copy()
    result = f(s)
    assert result == answer
    assert s == original
    assert result is not s


@pytest.mark.parametrize('f', [bubble_sort, merge_sort])
def test_sorting_correct_raise(f):
    """Проверяет, что при передаче строки сортировка вызывает TypeError"""
    with pytest.raises(TypeError, match='списком'):
        f('abc')


@pytest.mark.parametrize('f', [bubble_sort, merge_sort])
def test_sorting_stability(f):
    """Проверяет, что равные по значению int и float сохраняют взаимный порядок"""
    result = f([2, 1.0, 2.0, 1])
    assert result == [1, 1, 2, 2]
    assert [type(x) for x in result] == [float, int, int, float]


@pytest.mark.parametrize('left, right, answer', [
    ([], [], []),
    ([], [1, 2], [1, 2]),
    ([1, 2], [], [1, 2]),
    ([-1, 2, 4], [0, 2], [-1, 0, 2, 2, 4])
])
def test_merge_correct_answer(left, right, answer):
    """Проверяет слияние отсортированных списков, включая пустые"""
    assert merge(left, right) == answer


@pytest.mark.parametrize('left, right', [([], 'вфыровы'), (None, [])])
def test_merge_correct_raise(left, right):
    """Проверяет, что merge вызывает TypeError при передаче не списка"""
    with pytest.raises(TypeError, match='списками'):
        merge(left, right)
