def dfs(grafo, inicio, visitados=None):
    """
    Búsqueda en Profundidad (Depth-First Search).
    Explora lo más lejos posible a lo largo de cada rama antes de retroceder.
    """
    if visitados is None:
        visitados = set()
    
    visitados.add(inicio)
    print(inicio, end=" ")

    for proximo in grafo[inicio]:
        if proximo not in visitados:
            dfs(grafo, proximo, visitados)
    return visitados

if __name__ == "__main__":
    # Representación de un grafo como lista de adyacencia
    # A -- B -- D
    # |    |
    # C -- E
    grafo = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'E'],
        'D': ['B'],
        'E': ['B', 'C']
    }

    print("Recorrido DFS empezando desde 'A':")
    dfs(grafo, 'A')
    print() # Nueva línea
