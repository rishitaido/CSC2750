class TwoStacks:
    def __init__(self, n):
        self.size = n
        self.arr = [None] * n  
        self.left_top = -1  
        self.right_top = n  

    def push_left(self, item):
        if self.left_top < self.right_top - 1:  
            self.left_top += 1
            self.arr[self.left_top] = item
        else:
            print("Stack Overflow on Left")

    def push_right(self, item):
        if self.left_top < self.right_top - 1:  
            self.right_top -= 1
            self.arr[self.right_top] = item
        else:
            print("Stack Overflow on Right")

    def pop_left(self):
        if self.left_top >= 0:  
            popped_item = self.arr[self.left_top]
            self.left_top -= 1
            return popped_item
        else:
            print("Stack Underflow on Left")
            return None

    def pop_right(self):
        if self.right_top < self.size: 
            popped_item = self.arr[self.right_top]
            self.right_top += 1
            return popped_item
        else:
            print("Stack Underflow on Right")
            return None

    def len_left(self):
        return self.left_top + 1  

    def len_right(self):
        return self.size - self.right_top  


# Test code for TwoStacks class

def test_two_stacks():
    # Create a TwoStacks object with size 10
    stacks = TwoStacks(10)

    print("Initial Left Stack Length:", stacks.len_left())
    print("Initial Right Stack Length:", stacks.len_right())

    # Push items onto the left stack
    stacks.push_left(1)
    stacks.push_left(2)
    stacks.push_left(3)

    # Push items onto the right stack
    stacks.push_right(10)
    stacks.push_right(9)
    stacks.push_right(8)

    print("\nLeft Stack Length after pushing:", stacks.len_left())
    print("Right Stack Length after pushing:", stacks.len_right())

    # Pop items from the left stack
    print("\nPopped from Left Stack:", stacks.pop_left())
    print("Popped from Left Stack:", stacks.pop_left())

    # Pop items from the right stack
    print("\nPopped from Right Stack:", stacks.pop_right())
    print("Popped from Right Stack:", stacks.pop_right())

    print("\nLeft Stack Length after popping:", stacks.len_left())
    print("Right Stack Length after popping:", stacks.len_right())

    # Edge case testing for overflow and underflow
    for i in range(10):
        stacks.push_left(i)

    for i in range(10):
        stacks.push_right(i)

    # Popping from empty stacks
    stacks.pop_left()
    stacks.pop_right()

if __name__ == "__main__":
    test_two_stacks()

