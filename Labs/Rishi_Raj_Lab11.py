def extract_cycle(adj_list, start):
    visited = set()
    stack = []
    in_stack = set()

    def dfs(node):
        if node in in_stack:
            cycle_start_index = stack.index(node)
            return stack[cycle_start_index:] + [node]
        if node in visited:
            return []

        visited.add(node)
        stack.append(node)
        in_stack.add(node)

        for neighbor in adj_list[node]:
            cycle = dfs(neighbor)
            if cycle:
                return cycle

        stack.pop()
        in_stack.remove(node)
        return []

    return dfs(start)

# Adjacency list representing the graph
adj = [
    [1, 3],
    [2],
    [4],
    [],
    [0, 3],
    [2]
]

print(extract_cycle(adj, 0))  # Should print [0, 1, 2, 4, 0]
print(extract_cycle(adj, 1))  # Should print [1, 2, 4, 0, 1]
print(extract_cycle(adj, 3))  # Should print []
