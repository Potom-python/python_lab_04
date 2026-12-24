import pytest

from algorithms.stack import Stack


def test_empty_stack():
    """Проверяет, что у нового стека длина равна нулю и bool возвращает False"""
    stack = Stack()
    assert len(stack) == 0
    assert not stack


@pytest.mark.parametrize('item', [10, 0, 'abc', None])
def test_stack_push_and_peek(item):
    """Проверяет, что peek сохраняет добавленный элемент, а pop возвращает и удаляет его"""
    stack = Stack()
    stack.push(item)
    assert stack
    assert len(stack) == 1
    assert stack.peek() == item
    assert len(stack) == 1
    assert stack.pop() == item
    assert not stack


@pytest.mark.parametrize('items', [[1, 2, 3], [5, 5, 2], [0, None, 'abc']])
def test_stack_lifo(items):
    """Проверяет, что элементы извлекаются в порядке, обратном порядку добавления"""
    stack = Stack()
    for item in items:
        stack.push(item)

    for item in reversed(items):
        assert stack.peek() == item
        assert stack.pop() == item
    assert len(stack) == 0


@pytest.mark.parametrize('f', [Stack.pop, Stack.peek])
def test_empty_stack_raise(f):
    """Проверяет, что pop и peek вызывают IndexError для пустого стека"""
    stack = Stack()
    with pytest.raises(IndexError, match='пустым'):
        f(stack)
