#LISTAS DE ADYACENCIA
from collections import deque

grafo = {
    0: [1, 2],
    1: [3, 4],
    2: [5],
    3: [],
    4: [],
    5: []
}


# #NECESSARIES DATA STRUCTURES

# #STACK LIFO - DFS
# stack = []
# stack.append(1)
# stack.append(2)
# stack.append(3)

# elemento = stack.pop()
# print(elemento)
# print(stack)

# #QUEUE FIFO - BFS
# queue = deque()
# queue.append(1)
# queue.append(2)
# queue.append(3)
# elemento = queue.popleft()
# print(queue)

#DFS - CON STACK
def dfs(graph,start):
    visited = set()
    stack = [start]

    while stack:

        node=stack.pop()
        print(f"Visiting node:{node}")

        for neighbord in reversed(graph[node]):
            if neighbord not in visited:
                visited.add(neighbord)
                stack.append(neighbord)

dfs(grafo,0)

#BFS - Busqueda en Amplitud con QUEUE
def bfs(graph,start):
    visited = set([start])
    queue = deque([start])

    while queue:

        node=queue.popleft()
        print(f"Visiting node BFS:{node}")

        for neighbord in graph[node]:
            if neighbord not in visited:
                visited.add(node)
                queue.append(neighbord)


bfs(grafo,0)