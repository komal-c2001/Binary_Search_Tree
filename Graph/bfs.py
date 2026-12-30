from collections import deque
graph = {
    'A': ['B', 'C','D'],
    'B': ['A','C','D', 'F'],
    'C': ['A', 'B','D'],
    'D': ['A','B','C','G'],
    'E': ['F','G'],
    'F': ['E','B','G'],
    'G': ['E','F','D']
}

def bfs(graph,start):
    visited = set()
    queue = deque()
    visited.add(start)
    queue.append(start)
    while queue:
        node = queue.popleft()
        print(node ,end = " ")
        for i in graph[node]:
            if i not in visited:
                visited.add(i)
                queue.append(i)
bfs(graph,"E")