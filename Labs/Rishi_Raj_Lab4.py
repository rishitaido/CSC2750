from queue import Queue

class StackInAQueue:
    def __init__(self):
        self.q = Queue()
    
    def push(self, item):
        size = self.q.qsize()
        self.q.put(item)
        
        for _ in range(size):
            self.q.put(self.q.get())

    def pop(self):
        if self.q.empty():
            raise IndexError("pop from empty stack")
        return self.q.get()

    def __len__(self):
        return self.q.qsize()

    def top(self):
        if self.q.empty():
            raise IndexError("top from empty stack")
        top_item = self.q.get()
        self.q.put(top_item)
        

        for _ in range(self.q.qsize() - 1):
            self.q.put(self.q.get())
        return top_item
    def push_k_items(self, k, items): 
        for item in items[:k]: 
            self.q.put(item)
        
        size = self.q.qsize()
        for _ in range(size-k):
            self.q.put(self.q.get())
    
stack = StackInAQueue()

stack.push(1)
stack.push(2)
stack.push(3)
print("Top item after pushes:", stack.top())  

print("Popped item:", stack.pop())  

print("Top item after pop:", stack.top())  

stack.push_k_items(2, [4, 5, 6])
print("Top item after push_k_items:", stack.top())  

while len(stack) > 0:
    print("Popped item:", stack.pop())


