import pytest

from algorithms.stairs import stairs_recursive, stairs_iteration


@pytest.mark.parametrize('f', [stairs_recursive, stairs_iteration])
@pytest.mark.parametrize('n, answer', [
    (0, 1),
    (1, 1),
    (2, 2),
    (3, 3),
    (4, 5),
    (5, 8),
    (6, 13),
    (7, 21),
    (8, 34),
    (9, 55)
])
def test_stairs_correct_answer(f, n, answer):
    """Проверяет число способов подъёма для лестниц от 0 до 9 ступенек"""
    assert f(n) == answer


@pytest.mark.parametrize('f', [stairs_recursive, stairs_iteration])
def test_stairs_correct_raise(f):
    """Проверяет TypeError для строки и ValueError для отрицательного числа ступенек"""
    with pytest.raises(TypeError, match="целым"):
        f('sadasdsa')
    with pytest.raises(ValueError, match="неотриц"):
        f(-100)
