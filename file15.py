class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def safe_pop(self):
        if len(self.stack) == 0:
            print("Stack is empty, nothing to pop.")
            return None
        return self.stack.pop()

    def display(self):
        print(self.stack)

my_stack = Stack()
my_stack.push(10)
my_stack.push(20)
my_stack.display()

print(my_stack.safe_pop())
print(my_stack.safe_pop())
print(my_stack.safe_pop())