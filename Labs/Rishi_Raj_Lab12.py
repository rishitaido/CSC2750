import heapq
from collections import defaultdict
from typing import List

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))
        
        min_heap = [(0, k)] 
        shortest_time = {i: float('inf') for i in range(1, n + 1)}
        shortest_time[k] = 0
        
        while min_heap:
            current_time, node = heapq.heappop(min_heap)
            
            if current_time > shortest_time[node]:
                continue
            
            for neighbor, weight in graph[node]:
                time = current_time + weight
                if time < shortest_time[neighbor]:
                    shortest_time[neighbor] = time
                    heapq.heappush(min_heap, (time, neighbor))
        
        max_time = max(shortest_time.values())
        return max_time if max_time < float('inf') else -1

times = [[2,1,1],[2,3,1],[3,4,1]]
n = 4
k = 2
solution = Solution()
print(solution.networkDelayTime(times, n, k))  # Output: 2

times = [[1,2,1]]
n = 2
k = 1
solution = Solution()
print(solution.networkDelayTime(times, n, k))  # Output: 1

times = [[1,2,1]]
n = 2
k = 2
solution = Solution()
print(solution.networkDelayTime(times, n, k))  # Output: -1
