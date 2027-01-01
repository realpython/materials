import heapq
from queue import PriorityQueue

# list: Manually sorted queues
q = []
q.append((2, "code"))
q.append((1, "eat"))
q.append((3, "sleep"))
# Remember to re-sort every time a new element is inserted,
# or use bisect.insort()
q.sort(reverse=True)
while q:
    next_item = q.pop()
    print(next_item)

# heapq: List-based binary heaps
q = []
heapq.heappush(q, (2, "code"))
heapq.heappush(q, (1, "eat"))
heapq.heappush(q, (3, "sleep"))
while q:
    next_item = heapq.heappop(q)
    print(next_item)

# queue.PriorityQueue: Beautiful priority queues
q = PriorityQueue()
q.put((2, "code"))
q.put((1, "eat"))
q.put((3, "sleep"))
while not q.empty():
    next_item = q.get()
    print(next_item)
