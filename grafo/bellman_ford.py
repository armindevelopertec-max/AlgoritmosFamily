def bellman_ford(nodos, aristas, inicio):
    """
    Algoritmo de Bellman-Ford.
    Encuentra el camino más corto permitiendo pesos negativos.
    Detecta ciclos de peso negativo.
    aristas: [(u, v, peso), ...]
    """
    distancias = {nodo: float('inf') for nodo in nodos}
    distancias[inicio] = 0

    # Relajación de aristas |V| - 1 veces
    for _ in range(len(nodos) - 1):
        for u, v, peso in aristas:
            if distancias[u] != float('inf') and distancias[u] + peso < distancias[v]:
                distancias[v] = distancias[u] + peso

    # Verificación de ciclos negativos
    for u, v, peso in aristas:
        if distancias[u] != float('inf') and distancias[u] + peso < distancias[v]:
            print("El grafo contiene un ciclo de peso negativo")
            return None

    return distancias

if __name__ == "__main__":
    nodos = ['A', 'B', 'C', 'D']
    aristas = [
        ('A', 'B', 4),
        ('A', 'C', 5),
        ('B', 'D', 3),
        ('C', 'B', -10), # Peso negativo
        ('D', 'C', 3)
    ]

    inicio = 'A'
    resultado = bellman_ford(nodos, aristas, inicio)
    
    if resultado:
        print(f"Distancias desde {inicio}: {resultado}")
