from queue import Empty, LifoQueue

my_stack = LifoQueue()

my_stack.put("a")
my_stack.put("b")
my_stack.put("c")

print(my_stack)

print(my_stack.get())
print(my_stack.get())
print(my_stack.get())

try:
    my_stack.get_nowait()
except Empty:
    print("queue.Empty: the stack is empty")
