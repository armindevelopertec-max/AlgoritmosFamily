def merge_sort(lista):
    """
    Algoritmo Merge Sort.
    Divide la lista recursivamente hasta tener elementos individuales y luego los mezcla ordenadamente.
    Complejidad: O(n log n)
    """
    if len(lista) <= 1:
        return lista

    medio = len(lista) // 2
    izquierda = merge_sort(lista[:medio])
    derecha = merge_sort(lista[medio:])

    return merge(izquierda, derecha)

def merge(izquierda, derecha):
    resultado = []
    i = j = 0

    while i < len(izquierda) and j < len(derecha):
        if izquierda[i] < derecha[j]:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1
            
    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    return resultado

if __name__ == "__main__":
    numeros = [33, 10, 55, 71, 29, 1, 5, 99, 42]
    print(f"Original: {numeros}")
    ordenados = merge_sort(numeros)
    print(f"Merge Sort: {ordenados}")
