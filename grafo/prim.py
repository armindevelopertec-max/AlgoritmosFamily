import heapq

def prim(grafo, inicio):
    """
    Algoritmo de Prim.
    Encuentra el Árbol de Expansión Mínima (MST).
    grafo: {'A': [('B', 1), ('C', 3)], ...}
    """
    mst = []
    visitados = {inicio}
    aristas_candidatas = []

    # Agregar aristas del nodo inicial a la cola de prioridad
    for vecino, peso in grafo[inicio]:
        heapq.heappush(aristas_candidatas, (peso, inicio, vecino))

    while aristas_candidatas:
        peso, u, v = heapq.heappop(aristas_candidatas)

        if v not in visitados:
            visitados.add(v)
            mst.append((u, v, peso))

            for proximo_vecino, proximo_peso in grafo[v]:
                if proximo_vecino not in visitados:
                    heapq.heappush(aristas_candidatas, (proximo_peso, v, proximo_vecino))

    return mst

if __name__ == "__main__":
    grafo = {
        'A': [('B', 1), ('C', 3)],
        'B': [('A', 1), ('C', 3), ('D', 6)],
        'C': [('A', 3), ('B', 3), ('D', 4), ('E', 2)],
        'D': [('B', 6), ('C', 4), ('E', 5)],
        'E': [('C', 2), ('D', 5)]
    }

    resultado = prim(grafo, 'A')
    print("MST (Prim):")
    for u, v, peso in resultado:
        print(f"{u} - {v}: {peso}")
