from collections import deque

# --- DATOS (GRAFO) ---
graph = {
    'Anais': ['José', 'Ximena'],
    'José': ['Felipe'],
    'Ximena': ['Lisbeth','Felipe'],
    'Felipe': [],
    'Lisbeth': []
}

# Colores
WHITE, GRAY, BLACK = 'BLANCO', 'GRIS', 'NEGRO'

# ======================================================
# 2. DFS (PROFUNDIDAD) -> USA PILA (STACK)
# Lógica: Se pinta GRIS al APILAR (Descubierto).
#         Se pinta NEGRO al DESAPILAR (Si ya no tiene hijos).
#         *Truco*: Re-apilamos 'u' para pintarlo negro al volver.
# ======================================================
def dfs_colors_iterative(start,graph):
    print(f"\n--- DFS (Pila) ---")
    colors = {u: WHITE for u in graph}
    stack = [start] # <--- LIFO: Pila explícita
    
    while stack:
        u = stack.pop() # Sacamos el último agregado
        
        if colors[u] == WHITE:
            # 1. VISITA INICIAL: Marca GRIS y VUELVE A LA PILA (para procesar su cierre luego)
            colors[u] = GRAY
            stack.append(u) 
            print(f"Apilar {u} -> Color: {GRAY}")
            
            # Apilar vecinos (Invertido para orden visual correcto)
            for v in reversed(graph[u]):
                if colors[v] == WHITE:
                    stack.append(v)
                    
        elif colors[u] == GRAY:
            # 2. VISITA DE RETORNO (Backtracking): Ya vimos a sus hijos
            colors[u] = BLACK
            print(f"Desapilar {u} (Backtrack) -> Color: {BLACK}")

# EJECUCIÓN
dfs_colors_iterative('Anais',graph)