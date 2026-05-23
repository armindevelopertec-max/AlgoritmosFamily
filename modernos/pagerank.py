import numpy as np

def pagerank(grafo, d=0.85, iteraciones=100):
    """
    Algoritmo PageRank.
    grafo: Diccionario {página: [páginas_a_las_que_enlaza]}
    d: Factor de amortiguación (probabilidad de seguir un enlace)
    """
    paginas = sorted(grafo.keys())
    n = len(paginas)
    indice_pag = {pag: i for i, pag in enumerate(paginas)}
    
    # Inicializar rangos (todos iguales al principio)
    rangos = np.ones(n) / n
    
    # Matriz de transición
    M = np.zeros((n, n))
    for pag, enlaces in grafo.items():
        if enlaces:
            for destino in enlaces:
                M[indice_pag[destino], indice_pag[pag]] = 1 / len(enlaces)
        else:
            # Caso de "página sumidero" (sin enlaces): reparte a todos
            M[:, indice_pag[pag]] = 1 / n
            
    # Iteración del método de la potencia
    for _ in range(iteraciones):
        nuevos_rangos = (1 - d) / n + d * np.dot(M, rangos)
        if np.allclose(rangos, nuevos_rangos):
            break
        rangos = nuevos_rangos
        
    return {pag: rangos[i] for i, pag in enumerate(paginas)}

if __name__ == "__main__":
    # Red de ejemplo: A enlaza a B y C, B enlaza a C, C enlaza a A
    red = {
        'A': ['B', 'C'],
        'B': ['C'],
        'C': ['A'],
        'D': ['C'] # D es poco importante, pero enlaza a C
    }
    
    resultados = pagerank(red)
    
    print("Relevancia de las páginas (PageRank):")
    # Ordenar por importancia
    for pag, score in sorted(resultados.items(), key=lambda x: x[1], reverse=True):
        print(f"Página {pag}: {score:.4f}")
