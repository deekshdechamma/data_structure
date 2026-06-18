def dfs(graph, node, visited):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)
        level=0

        for neighbour in graph[node]:
            dfs(graph, neighbour, visited)
            print("\nLevel=", level)
            level+=1


graph = {
    0: [1, 2],
    1: [3, 4],
    2: [],
    3: [],
    4: []
}

visited = set()
print("DFS traversal starting from node 0:")
dfs(graph, 0, visited)
