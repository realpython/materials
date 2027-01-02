from collections import deque

my_stack = deque()

my_stack.append("a")
my_stack.append("b")
my_stack.append("c")

print(my_stack)

print(my_stack.pop())
print(my_stack.pop())
print(my_stack.pop())

try:
    my_stack.pop()
except IndexError as error:
    print(f"IndexError: {error}")
