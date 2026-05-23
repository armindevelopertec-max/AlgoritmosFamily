def heapify(lista, n, i):
    """Convierte un subárbol en un montón (heap)."""
    mayor = i
    izquierda = 2 * i + 1
    derecha = 2 * i + 2

    if izquierda < n and lista[i] < lista[izquierda]:
        mayor = izquierda

    if derecha < n and lista[mayor] < lista[derecha]:
        mayor = derecha

    if mayor != i:
        lista[i], lista[mayor] = lista[mayor], lista[i]
        heapify(lista, n, mayor)

def heap_sort(lista):
    """
    Algoritmo Heap Sort.
    Usa una estructura de datos de montón para ordenar.
    Complejidad: O(n log n)
    """
    n = len(lista)

    # Construir el montón (maxheap)
    for i in range(n // 2 - 1, -1, -1):
        heapify(lista, n, i)

    # Extraer elementos uno por uno
    for i in range(n - 1, 0, -1):
        lista[i], lista[0] = lista[0], lista[i]
        heapify(lista, i, 0)
    
    return lista

if __name__ == "__main__":
    numeros = [12, 11, 13, 5, 6, 7]
    print(f"Original: {numeros}")
    ordenados = heap_sort(numeros[:]) # Copia para no modificar original
    print(f"Heap Sort: {ordenados}")
