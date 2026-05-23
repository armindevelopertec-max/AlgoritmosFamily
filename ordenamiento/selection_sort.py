def selection_sort(lista):
    """
    Algoritmo Selection Sort.
    Busca repetidamente el elemento mínimo de la parte no ordenada y lo coloca al principio.
    Complejidad: O(n²)
    """
    for i in range(len(lista)):
        min_idx = i
        for j in range(i + 1, len(lista)):
            if lista[j] < lista[min_idx]:
                min_idx = j
        lista[i], lista[min_idx] = lista[min_idx], lista[i]
    return lista

if __name__ == "__main__":
    numeros = [64, 25, 12, 22, 11]
    print(f"Original: {numeros}")
    ordenados = selection_sort(numeros[:])
    print(f"Selection Sort: {ordenados}")
