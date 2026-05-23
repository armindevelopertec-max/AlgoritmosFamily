def bubble_sort(lista):
    """
    Algoritmo Bubble Sort.
    Compara elementos adyacentes y los intercambia si están en el orden incorrecto.
    Complejidad: O(n²)
    """
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista

if __name__ == "__main__":
    numeros = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original: {numeros}")
    ordenados = bubble_sort(numeros[:])
    print(f"Bubble Sort: {ordenados}")
