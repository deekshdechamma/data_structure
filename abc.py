start = "A"
visited = [start]

edges = [
    ['A', 'B'],
    ['B', 'C'],
    ['C', 'D']
]

for i in range(10):
    for u, v in edges:
        if u in visited and v not in visited:
            visited.append(v)
        if v in visited and u not in visited:
            visited.append(u)

print(visited)
print(len(visited))