from collections import deque
import heapq

# GRAFO DE EJEMPLO (De tu imagen)
graph_social = {
    'Ana': ['Bob', 'Carlos'],
    'Bob': ['Ana', 'David', 'Eva'],
    'Carlos': ['Ana', 'Eva'],
    'David': ['Bob', 'Felipe'],
    'Eva': ['Bob', 'Carlos', 'Felipe'],
    'Felipe': ['David', 'Eva']
}

# ==========================================
# 1. BFS (Tu favorito para "saltos" simples)
# USA: COLA (deque) -> FIFO
# ==========================================
def bfs_shortest_path(graph, start, target):
    # Estructuras iterativas
    queue = deque([(start, 0)])  # Guardamos (nodo, distancia)
    visited = {start}
    
    while queue:
        u, dist = queue.popleft() # <--- Saca el MÁS ANTIGUO (Cola)
        
        if u == target:
            return dist
            
        for v in graph.get(u, []):
            if v not in visited:
                visited.add(v)
                queue.append((v, dist + 1)) # <--- Agrega al FINAL
    return -1

# ==========================================
# 2. DIJKSTRA (El hermano mayor con pesos)
# USA: HEAP (Priority Queue) -> Menor costo primero
# ==========================================
def dijkstra_shortest_path(graph, start, target):
    # Estructuras iterativas
    # (costo, nodo) -> El heap ordena por costo automáticamente
    priority_queue = [(0, start)] 
    visited = set()
    
    while priority_queue:
        cost, u = heapq.heappop(priority_queue) # <--- Saca el de MENOR COSTO
        
        if u in visited: continue
        visited.add(u)
        
        if u == target:
            return cost
            
        # Asumimos peso 1 para comparar con BFS
        weight = 1 
        for v in graph.get(u, []):
            if v not in visited:
                heapq.heappush(priority_queue, (cost + weight, v))
    return -1

# Probando ambos
print(f"Distancia BFS (Ana->Felipe): {bfs_shortest_path(graph_social, 'Ana', 'Felipe')}")
print(f"Distancia Dijkstra (Ana->Felipe): {dijkstra_shortest_path(graph_social, 'Ana', 'Felipe')}")