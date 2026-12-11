class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        try:
            return self._items.pop()
        except IndexError:
            print("Empty stack")

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Stack({self._items})"


if __name__ == "__main__":
    stack = Stack()

    # Push items onto the top of the stack
    stack.push(1)
    stack.push(2)

    # User-friendly printing format
    print(repr(stack))
    print(stack)

    # Retrieve the length of the stack
    print(len(stack))

    # Pop items from the top of the stack
    print(stack.pop())
    print(stack.pop())
    stack.pop()
    print(repr(stack))
