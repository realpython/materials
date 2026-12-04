from collections import deque
from queue import Empty, LifoQueue

# list: Simple, built-in stacks
s = []
s.append("eat")
s.append("sleep")
s.append("code")
print(s)
print(s.pop())
print(s.pop())
print(s.pop())
try:
    s.pop()
except IndexError as error:
    print(f"IndexError: {error}")

# collections.deque: Fast and robust stacks
s = deque()
s.append("eat")
s.append("sleep")
s.append("code")
print(s)
print(s.pop())
print(s.pop())
print(s.pop())
try:
    s.pop()
except IndexError as error:
    print(f"IndexError: {error}")

# queue.LifoQueue: Locking semantics for parallel computing
s = LifoQueue()
s.put("eat")
s.put("sleep")
s.put("code")
print(s)
print(s.get())
print(s.get())
print(s.get())
try:
    s.get_nowait()
except Empty:
    print("queue.Empty")
# Calling s.get() now would block and wait forever.
