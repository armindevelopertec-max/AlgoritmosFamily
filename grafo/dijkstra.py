import heapq

def dijkstra(grafo, inicio):
    """
    Algoritmo de Dijkstra.
    Encuentra el camino más corto desde un nodo de origen a todos los demás.
    El grafo se representa como un diccionario de listas de adyacencia con pesos:
    {'A': [('B', 1), ('C', 4)], ...}
    """
    # Diccionario para almacenar la distancia mínima a cada nodo
    distancias = {nodo: float('inf') for nodo in grafo}
    distancias[inicio] = 0
    
    # Cola de prioridad: (distancia, nodo)
    cola_prioridad = [(0, inicio)]

    while cola_prioridad:
        distancia_actual, nodo_actual = heapq.heappop(cola_prioridad)

        # Si ya encontramos un camino más corto, ignoramos
        if distancia_actual > distancias[nodo_actual]:
            continue

        for vecino, peso in grafo[nodo_actual]:
            distancia = distancia_actual + peso

            # Si encontramos un camino más corto hacia el vecino
            if distancia < distancias[vecino]:
                distancias[vecino] = distancia
                heapq.heappush(cola_prioridad, (distancia, vecino))

    return distancias

if __name__ == "__main__":
    # Grafo de ejemplo: (nodo_destino, peso)
    grafo = {
        'A': [('B', 1), ('C', 4)],
        'B': [('A', 1), ('C', 2), ('D', 5)],
        'C': [('A', 4), ('B', 2), ('D', 1)],
        'D': [('B', 5), ('C', 1)]
    }

    inicio = 'A'
    resultados = dijkstra(grafo, inicio)

    print(f"Distancias mínimas desde el nodo {inicio}:")
    for nodo, distancia in resultados.items():
        print(f"Hasta {nodo}: {distancia}")
