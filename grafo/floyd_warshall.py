def floyd_warshall(nodos, grafo_matriz):
    """
    Algoritmo de Floyd-Warshall.
    Encuentra el camino más corto entre todos los pares de nodos.
    grafo_matriz: matriz de adyacencia (infinito si no hay conexión)
    """
    n = len(nodos)
    dist = [fila[:] for fila in grafo_matriz] # Copia de la matriz

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    
    return dist

if __name__ == "__main__":
    nodos = ['A', 'B', 'C', 'D']
    INF = float('inf')
    
    # Matriz de adyacencia
    # De A B C D
    grafo = [
        [0,   5,   INF, 10],  # A
        [INF, 0,   3,   INF], # B
        [INF, INF, 0,   1],   # C
        [INF, INF, INF, 0]    # D
    ]

    resultado = floyd_warshall(nodos, grafo)
    
    print("Matriz de distancias mínimas (Floyd-Warshall):")
    for fila in resultado:
        print(fila)
