class Node:
    def __init__(self, pid, burst_time):
        self.pid = pid
        self.burst_time = burst_time
        self.next = None

class CircularLinkedList:
    def __init__(self):
        self.head = None

    def append(self, pid, burst_time):
        new_node = Node(pid, burst_time)
        if not self.head:
            self.head = new_node
            new_node.next = self.head  # Circular link
        else:
            curr = self.head
            while curr.next != self.head:
                curr = curr.next
            curr.next = new_node
            new_node.next = self.head

    def remove(self, node):
        if self.head == node and self.head.next == self.head:  # Only one node in the list
            self.head = None
        else:
            curr = self.head
            prev = None
            while curr != node:
                prev = curr
                curr = curr.next
            if curr == self.head:
                # If we're removing the head node, find the last node
                while curr.next != self.head:
                    curr = curr.next
                curr.next = self.head.next
                self.head = self.head.next
            else:
                prev.next = curr.next

    def display(self):
        if not self.head:
            print("No processes in the list.")
            return
        curr = self.head
        while True:
            print(f"Process {curr.pid}: Remaining Burst Time = {curr.burst_time}")
            curr = curr.next
            if curr == self.head:
                break

    def is_empty(self):
        return self.head is None

def round_robin_scheduler(processes, quantum_time):
    cll = CircularLinkedList()

    # Add processes to the circular linked list
    for pid, burst_time in processes:
        cll.append(pid, burst_time)

    # Display the initial list
    print("Processes in the list:")
    cll.display()

    time_elapsed = 0
    current = cll.head

    print("Starting Round Robin Scheduling")

    while not cll.is_empty():
        print(f"Time: {time_elapsed}, Processing PID: {current.pid}")
        if current.burst_time > quantum_time:
            current.burst_time -= quantum_time
            time_elapsed += quantum_time
            print(f"Process {current.pid} now has {current.burst_time} units remaining.")
        else:
            time_elapsed += current.burst_time
            print(f"Process {current.pid} completed.")
            next_node = current.next
            cll.remove(current)
            current = next_node
            if cll.is_empty():
                break
            continue  # Move to the next process if the current one is completed

        # Move to the next process in the circular list
        current = current.next

    print(f"All processes completed. Total time elapsed: {time_elapsed} units.")

# Example usage
if __name__ == "__main__":
    processes = [(1, 10), (2, 5), (3, 8)]  # (PID, Burst Time)
    quantum_time = 4

    round_robin_scheduler(processes, quantum_time)
