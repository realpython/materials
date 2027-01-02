class Queue:
    def __init__(self):
        self._items = []

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        try:
            return self._items.pop(0)
        except IndexError:
            print("Empty queue")

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Queue({self._items})"


if __name__ == "__main__":
    queue = Queue()

    # Enqueue items at the end of the queue
    queue.enqueue(1)
    queue.enqueue(2)
    print(queue)
    print(len(queue))

    # Dequeue items from the front of the queue
    print(queue.dequeue())
    print(queue.dequeue())
    queue.dequeue()
    print(queue)
