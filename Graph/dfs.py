graph = {
    'A': ['B', 'C','D'],
    'B': ['A','C','D', 'F'],
    'C': ['A', 'B','D'],
    'D': ['A','B','C','G'],
    'E': ['F','G'],
    'F': ['E','B','G'],
    'G': ['E','F','D']
}
visited = set()

def dfs(node):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbour in graph[node]:
            dfs(neighbour)

dfs('E')