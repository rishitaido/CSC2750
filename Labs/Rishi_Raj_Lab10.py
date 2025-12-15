import heapq

class TaskManager:
    def __init__(self):
        self._task_heap = []
        self._task_map = {}
        self._counter = 0 

    def add_task(self, task_name, priority_level):
        if task_name in self._task_map:
            print(f"Task '{task_name}' already exists. Use `change_priority` to modify its priority.")
            return
        entry = (-priority_level, self._counter, task_name)  
        heapq.heappush(self._task_heap, entry)
        self._task_map[task_name] = entry
        self._counter += 1
        print(f"Task '{task_name}' added with priority {priority_level}.")

    def get_most_urgent_task(self):
        if not self._task_heap:
            return "No tasks available."
        return self._task_heap[0][2]

    def finish_most_urgent_task(self):
        if not self._task_heap:
            return "No tasks available."
        _, _, task_name = heapq.heappop(self._task_heap)
        del self._task_map[task_name]
        return task_name

    def get_next_n_tasks(self, n):
        return [self._task_heap[i][2] for i in range(min(n, len(self._task_heap)))]

    def get_last_n_tasks(self, n):
        sorted_tasks = sorted(self._task_heap, key=lambda x: (-x[0], x[1]))
        return [sorted_tasks[i][2] for i in range(min(n, len(sorted_tasks)))]

    def change_priority(self, task_name, new_priority):
        if task_name not in self._task_map:
            print(f"Task '{task_name}' does not exist.")
            return
        self.remove_task(task_name)
        self.add_task(task_name, new_priority)

    def remove_task(self, task_name):
        entry = self._task_map.pop(task_name)
        entry = (-float('inf'), entry[1], entry[2])  
        heapq.heappush(self._task_heap, entry)
        
        
        while self._task_heap and self._task_heap[0][0] == -float('inf'):
            heapq.heappop(self._task_heap)


if __name__ == "__main__":
    tm = TaskManager()

    tm.add_task("task1", 5)
    tm.add_task("task2", 2)
    tm.add_task("task3", 8)
    tm.add_task("task4", 3)
    tm.add_task("task5", 10)

    # Get the most urgent task
    print("Most urgent task:", tm.get_most_urgent_task())

    # Finish the most urgent task
    print("Finishing most urgent task:", tm.finish_most_urgent_task())

    # Get the most urgent task after finishing one
    print("Most urgent task after finishing one:", tm.get_most_urgent_task())

    # Get the next 3 tasks with the highest priority
    print("Next 3 tasks:", tm.get_next_n_tasks(3))

    # Get the last 2 tasks with the lowest priority
    print("Last 2 tasks:", tm.get_last_n_tasks(2))

    # Change priority of a task
    tm.change_priority("task4", 9)
    print("Most urgent task after priority change:", tm.get_most_urgent_task())
