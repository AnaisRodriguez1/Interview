# 3. BFS (Grafo Figura 1 aproximado)
# Nodos: 1, 2, 3, 4, 5, 6. Fuente: 3.
from collections import deque

adj_bfs = {
    1: [2, 4],
    2: [5],
    3: [5, 6],
    4: [2],
    5: [4],
    6: [6]
}

def bfs_details(graph, s):
    # Inicialización
    color = {u: 'WHITE' for u in graph}
    d = {u: float('inf') for u in graph}
    pi = {u: None for u in graph}
    
    color[s] = 'GRAY'
    d[s] = 0
    pi[s] = None
    Q = deque([s])

    while Q:
        u = Q.popleft()
        print(f"  Visitando {u} | Q actual: {list(Q)}") # Estado de la Queue
        for v in graph[u]:
            if color[v] == 'WHITE':
                color[v] = 'GRAY'
                d[v] = d[u] + 1
                pi[v] = u
                Q.append(v)
        color[u] = 'BLACK'
    
    # Resultados finales
    print("  Distancias d[v]:", d)
    print("  Predecesores pi[v]:", pi)

bfs_details(adj_bfs, 3)