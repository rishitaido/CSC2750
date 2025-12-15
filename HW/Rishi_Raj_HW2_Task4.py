def is_bipartite(graph):
    color = {}

    for node in range(len(graph)):
        if node not in color:
            queue = [node]
            color[node] = 0
            while queue:
                current = queue.pop(0)
                for neighbor in graph[current]:
                    if neighbor not in color:
                        color[neighbor] = 1 - color[current]
                        queue.append(neighbor)
                    elif color[neighbor] == color[current]:
                        return False
    return True

# Example usage:
graph1 = [[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]
graph2 = [[1, 3], [0, 2], [1, 3], [0, 2]]

print(is_bipartite(graph1))  # Output: False
print(is_bipartite(graph2))  # Output: True
