class Stack:
    def __init__(self):
        self._items = []

    def is_empty(self):
        return len(self._items) == 0

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def size(self):
        return len(self._items)


def is_balanced(line: str) -> bool:
    s = Stack()
    for i in line:
        if i in "([{":
            s.push(i)
        elif i in ")]}":
            if s.is_empty():
                return False
            top = s.pop()
            if top == "(" and i != ")":
                return False
            if top == "[" and i != "]":
                return False
            if top == "{" and i != "}":
                return False
    return s.is_empty()


s = input("Введите строку со скобками: ")
if is_balanced(s):
    print("Сбалансированно")
else:
    print("Несбалансированно")