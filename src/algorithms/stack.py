from typing import Any

class Stack:
    """Реализация стека"""
    def __init__(self) -> None:
        """Инициализирует стек"""
        self.stack = []

    def push(self, item: Any) -> None:
        """Добавление элемента"""
        self.stack.append(item)

    def pop(self) -> Any:
        """Взять и вернуть первый на выход элемент"""
        if not self.stack:
            raise IndexError('Стек не должен быть пустым')
        return self.stack.pop()

    def peek(self) -> Any:
        """Возвращает 1 элемент на выход"""
        if not self.stack:
            raise IndexError('Стек не должен быть пустым')
        return self.stack[-1]

    def __len__(self) -> int:
        """Возвращает длину стека"""
        return len(self.stack)

    def __bool__(self) -> bool:
        """Проверяет на пустоту стек"""
        if self.stack:
            return True
        return False
