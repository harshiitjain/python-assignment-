from collections import deque

class Queue:
    def __init__(self):
        self.queue = deque()

    def enqueue(self, item):
        self.queue.append(item)

    def safe_dequeue(self):
        if len(self.queue) == 0:
            print("Queue is empty, cannot dequeue.")
            return None
        return self.queue.popleft()

    def display(self):
        print(list(self.queue))

my_queue = Queue()
my_queue.enqueue("Task 1")
my_queue.enqueue("Task 2")
my_queue.display()

print(my_queue.safe_dequeue())
print(my_queue.safe_dequeue())
print(my_queue.safe_dequeue())