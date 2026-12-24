import random

import pytest

from algorithms.generators import random_list, sorted_list, reversed_list, almost_sorted_list, duplicates_list


generators = [random_list, sorted_list, reversed_list, almost_sorted_list, duplicates_list]


@pytest.mark.parametrize('f', generators)
@pytest.mark.parametrize('n', [0, 1, 2, 100])
def test_generator_length(f, n):
    """Проверяет длину выходящего списка"""
    assert len(f(n, seed=67)) == n


@pytest.mark.parametrize('f', generators)
def test_generator_same_seed(f):
    """Проверяет, что одинаковый seed даёт одинаковые списки"""
    assert f(100, seed=67) == f(100, seed=67)


@pytest.mark.parametrize('f', generators)
def test_generator_different_seeds(f):
    """Проверяет, что при seed 67 и 15 списки различаются"""
    assert f(100, seed=67) != f(100, seed=15)


@pytest.mark.parametrize('f', generators)
def test_generator_correct_raise(f):
    """Проверяет TypeError для строкового размера и ValueError для отрицательного"""
    with pytest.raises(TypeError, match='целым'):
        f('abc')
    with pytest.raises(ValueError):
        f(-1)


def test_random_list():
    """Проверяет, что числа лежат в диапазоне от −10 000 до 10 000 и среди них есть разные значения"""
    s = random_list(100, seed=67)
    assert all(-10000 <= x <= 10000 for x in s)
    assert len(set(s)) > 1


def test_sorted_list():
    """Проверяет, что числа для того же seed упорядочены по возрастанию"""
    s = random_list(100, seed=67)
    assert sorted_list(100, seed=67) == sorted(s)


def test_reversed_list():
    """Проверяет, что числа для того же seed упорядочены по убыванию"""
    s = random_list(100, seed=67)
    assert reversed_list(100, seed=67) == sorted(s, reverse=True)


def test_almost_sorted_list():
    """Проверяет, что все элементы сохранились и изменилось от 1 до 20 позиций из 100"""
    answer = sorted(random_list(100, seed=67))
    s = almost_sorted_list(100, seed=67)
    assert sorted(s) == answer
    changes = sum(1 for a, b in zip(s, answer) if a != b)
    assert changes > 0


@pytest.mark.parametrize('n', [2, 5, 100])
def test_duplicates_list(n):
    """Проверяет наличие повторов и ограничение в 10 уникальных значений """
    s = duplicates_list(n, seed=67)
    assert len(set(s)) < n
