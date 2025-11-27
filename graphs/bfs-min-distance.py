from collections import deque

def bfs_distancia_minima(graph,s,t):
    """
    Calcula la distantia minima entre s y t usando BFS
    s: source - nodo origen
    t: target - nodo destino
    """

    print(f"="*60)
    print(f"BFS: Buscando camino de {s} a {t}")
    print(f"="*60)

    visited = {s}
    distances = {s:0}
    predecessor = {s: None}
    queue = deque([s])

    print("Inicialización")
    print(f"Cola: {list(queue)}")
    print(f"Visited: {visited}")
    print(f"Distances = {distances}")

    iteration = 0

    while queue:
        iteration+=1
        print(f"Iteración: {iteration}")

        u = queue.popleft()
        print(f"Explorando el nodo {u}")
        print(f"Cola antes de procesar vecinos: {list(queue)}")

        ######################### Si encontramos el camino
        if u == t:
            print("NUEVO DESTINO ENCONTRADO!")
            print(f"Distancia mínima entre {s} a {t}: {distances[t]}")

            path = []
            current = t

            while current is not None:
                path.append(current)
                current =  predecessor[current]
            path.reverse()

            print(f"Camino: {' ->'.join(map(str,path))}")
            return(distances[t],path)
        
        #################################################Explorar vecinos
        print(f"Vecinos de {u}: {graph.get(u,[])}")

        for v in graph.get(u,[]): #o graph[node]
            if v not in visited:
                visited.add(v)
                distances[v] = distances[u] + 1
                predecessor[v] = u
                queue.append(v)
                print(f"    -> Descubierto {v}")



print(f"="*60)
print(f"Ejemplo 1: Red Social Conectada")
print("="*60)

graph1 = {
    'Ana': ['Bob', 'Carlos'],
    'Bob': ['Ana', 'David', 'Eva'],
    'Carlos': ['Ana', 'Eva'],
    'David': ['Bob', 'Felipe'],
    'Eva': ['Bob', 'Carlos', 'Felipe'],
    'Felipe': ['David', 'Eva']
}

bfs_distancia_minima(graph1,'Ana','Felipe')