import heapq

class PercentileMonitor:
    def __init__(self):
        self.lower_half = []  # Max-heap (stores the smaller half, inverted as negatives)
        self.upper_half = []  # Min-heap (stores the larger half)

    def add(self, num):
        if not self.lower_half or num <= -self.lower_half[0]:
            heapq.heappush(self.lower_half, -num)
        else:
            heapq.heappush(self.upper_half, num)

        if len(self.lower_half) > len(self.upper_half) + 1:
            heapq.heappush(self.upper_half, -heapq.heappop(self.lower_half))
        elif len(self.upper_half) > len(self.lower_half):
            heapq.heappush(self.lower_half, -heapq.heappop(self.upper_half))

    def get_25th(self):
        total_size = len(self.lower_half) + len(self.upper_half)
        target_index = total_size // 4

        if target_index < len(self.lower_half):
            return -sorted(self.lower_half)[target_index]
        else:
            return sorted(self.upper_half)[target_index - len(self.lower_half)]

    def get_75th(self):
        total_size = len(self.lower_half) + len(self.upper_half)
        target_index = 3 * total_size // 4

        if target_index < len(self.lower_half):
            return -sorted(self.lower_half)[target_index]
        else:
            return sorted(self.upper_half)[target_index - len(self.lower_half)]

monitor = PercentileMonitor()
data_stream = [13, 24, 28, 32, 33, 39, 40, 45, 46, 55, 56, 57, 58, 59, 60, 67, 68, 71, 74, 75, 80, 83, 84, 89, 90]

for num in data_stream:
    monitor.add(num)

print("25th percentile:", monitor.get_25th())  # Expected: 40
print("75th percentile:", monitor.get_75th())  # Expected: 74
