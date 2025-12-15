class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def insert_into_sorted_circular_list(head, insertVal):
    new_node = Node(insertVal)
    
    # Case 1: If the list is empty
    if not head:
        new_node.next = new_node
        return new_node
    
    prev, curr = head, head.next
    inserted = False
    
    while True:
        # Case 2: Insert in the middle of the list (e.g., between prev and curr)
        if prev.val <= insertVal <= curr.val:
            prev.next = new_node
            new_node.next = curr
            inserted = True
            break
        
        # Case 3: Insert before the "wrap-around" point
        if prev.val > curr.val:  # This is the point where the list "wraps around"
            if insertVal >= prev.val or insertVal <= curr.val:
                prev.next = new_node
                new_node.next = curr
                inserted = True
                break
        
        prev, curr = curr, curr.next
        
        # If we've gone around the list once and no position was found, insert the value after any node (this is necessary for uniform lists)
        if prev == head:
            break
    
    # Case 4: If we didn't insert in the loop (happens when all values are the same)
    if not inserted:
        prev.next = new_node
        new_node.next = curr
    
    return head

head = Node(3)
node2 = Node(4)
node3 = Node(1)
head.next = node2
node2.next = node3
node3.next = head

inserted_head = insert_into_sorted_circular_list(head, 2)

curr = inserted_head
for _ in range(4): 
    print(curr.val, end=" -> ")
    curr = curr.next


