from collections import deque

ticket_queue = deque()
print(ticket_queue)

# People arrive to the queue
ticket_queue.append("Jane")
ticket_queue.append("John")
ticket_queue.append("Linda")
print(ticket_queue)

# People bought their tickets
print(ticket_queue.popleft())
print(ticket_queue.popleft())
print(ticket_queue.popleft())

# No people on the queue
try:
    ticket_queue.popleft()
except IndexError as error:
    print(f"IndexError: {error}")
