class ListNode:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next

def get_cycle_length(head):
    slow = head
    fast = head
    
    
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        
        
        if slow == fast:
            
            length = 1
            current = slow.next
            while current != slow:
                current = current.next
                length += 1
            return length
    
    
    return 0


head = ListNode(1)
second = ListNode(2)
third = ListNode(3)
fourth = ListNode(4)

head.next = second
second.next = third
third.next = fourth
fourth.next = second  

print(get_cycle_length(head))  
