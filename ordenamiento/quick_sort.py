def quick_sort(lista):
    """
    Algoritmo Quick Sort.
    Utiliza un pivote para dividir la lista en elementos menores y mayores.
    Complejidad promedio: O(n log n)
    """
    if len(lista) <= 1:
        return lista
    
    pivote = lista[len(lista) // 2]
    izquierda = [x for x in lista if x < pivote]
    medio = [x for x in lista if x == pivote]
    derecha = [x for x in lista if x > pivote]
    
    return quick_sort(izquierda) + medio + quick_sort(derecha)

if __name__ == "__main__":
    numeros = [33, 10, 55, 71, 29, 1, 5, 99, 42]
    print(f"Original: {numeros}")
    ordenados = quick_sort(numeros)
    print(f"Quick Sort: {ordenados}")
