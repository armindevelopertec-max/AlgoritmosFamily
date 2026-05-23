def insertion_sort(lista):
    """
    Algoritmo Insertion Sort.
    Construye la lista ordenada de uno en uno, insertando cada elemento en su posición.
    Complejidad: O(n²)
    """
    for i in range(1, len(lista)):
        clave = lista[i]
        j = i - 1
        while j >= 0 and clave < lista[j]:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = clave
    return lista

if __name__ == "__main__":
    numeros = [12, 11, 13, 5, 6]
    print(f"Original: {numeros}")
    ordenados = insertion_sort(numeros[:])
    print(f"Insertion Sort: {ordenados}")
