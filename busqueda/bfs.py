from collections import deque

def bfs(grafo, inicio):
    """
    Búsqueda en Anchura (Breadth-First Search).
    Explora todos los vecinos del nodo actual antes de pasar a los del siguiente nivel.
    """
    visitados = set([inicio])
    cola = deque([inicio])

    while cola:
        vertice = cola.popleft()
        print(vertice, end=" ")

        for vecino in grafo[vertice]:
            if vecino not in visitados:
                visitados.add(vecino)
                cola.append(vecino)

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

    print("Recorrido BFS empezando desde 'A':")
    bfs(grafo, 'A')
    print() # Nueva línea
