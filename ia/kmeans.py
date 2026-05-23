import numpy as np
import random

def calcular_distancia(p1, p2):
    return np.sqrt(np.sum((p1 - p2)**2))

def k_means(datos, k, max_iter=100):
    # 1. Inicializar centroides aleatoriamente eligiendo puntos de los datos
    centroides = datos[random.sample(range(len(datos)), k)]
    
    for _ in range(max_iter):
        # 2. Asignar cada punto al centroide más cercano
        clusters = [[] for _ in range(k)]
        for punto in datos:
            distancias = [calcular_distancia(punto, c) for c in centroides]
            indice_cluster = np.argmin(distancias)
            clusters[indice_cluster].append(punto)
        
        # 3. Recalcular centroides (promedio de los puntos del cluster)
        nuevos_centroides = []
        for i in range(k):
            if clusters[i]:
                nuevos_centroides.append(np.mean(clusters[i], axis=0))
            else:
                nuevos_centroides.append(centroides[i]) # Mantener si está vacío
        
        nuevos_centroides = np.array(nuevos_centroides)
        
        # Si los centroides no cambian, hemos terminado
        if np.all(centroides == nuevos_centroides):
            break
            
        centroides = nuevos_centroides
        
    return centroides, clusters

if __name__ == "__main__":
    # Datos de ejemplo (2D)
    datos = np.array([
        [1, 2], [1, 4], [1, 0],
        [10, 2], [10, 4], [10, 0]
    ])

    k = 2
    centroides, clusters = k_means(datos, k)

    print(f"Centroides finales para k={k}:")
    for i, c in enumerate(centroides):
        print(f"Cluster {i}: {c}")
