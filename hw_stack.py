class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        """Проверка стека на пустоту. Метод возвращает True или False"""
        return len(self.items) == 0

    def push(self, item):
        """Добавляет новый элемент на вершину стека"""
        self.items.append(item)

    def pop(self):
        """Удаляет верхний элемент стека и возвращает верхний элемент стека"""
        if not self.is_empty():
            return self.items.pop()
        else:
            raise IndexError("Попытка удалить элемент из пустого стека")

    def peek(self):
        """Возвращает верхний элемент стека, но не удаляет его"""
        if not self.is_empty():
            return self.items[-1]
        else:
            raise IndexError("Попытка получить элемент из пустого стека")

    def size(self):
        """Возвращает количество элементов в стеке"""
        return len(self.items)


# stack = Stack()
# print(stack.is_empty())

# stack.push('x')
# stack.push('y')
# stack.push('z')

# print(stack.peek())
# print(stack.size())

# item = stack.pop()
# print(item)

# print(stack.is_empty())
