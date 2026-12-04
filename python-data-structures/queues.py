from collections import deque
import multiprocessing
from queue import Empty, Queue

# list: Terribly sloooow queues
q = []
q.append("eat")
q.append("sleep")
q.append("code")
print(q)
# Careful: This is slow!
print(q.pop(0))

# collections.deque: Fast and robust queues
q = deque()
q.append("eat")
q.append("sleep")
q.append("code")
print(q)
print(q.popleft())
print(q.popleft())
print(q.popleft())
try:
    q.popleft()
except IndexError as error:
    print(f"IndexError: {error}")

# queue.Queue: Locking semantics for parallel computing
q = Queue()
q.put("eat")
q.put("sleep")
q.put("code")
print(q)
print(q.get())
print(q.get())
print(q.get())
try:
    q.get_nowait()
except Empty:
    print("queue.Empty")
# Calling q.get() now would block and wait forever.

# multiprocessing.Queue: Shared job queues
if __name__ == "__main__":
    q = multiprocessing.Queue()
    q.put("eat")
    q.put("sleep")
    q.put("code")
    print(q)
    print(q.get())
    print(q.get())
    print(q.get())
    # Calling q.get() now would block and wait forever.
