def busqueda_lineal(lista, objetivo):
    """
    Busca un elemento en una lista recorriéndola uno por uno.
    Retorna el índice del elemento si se encuentra, de lo contrario retorna -1.
    """
    for i in range(len(lista)):
        if lista[i] == objetivo:
            return i
    return -1

if __name__ == "__main__":
    # Pruebas
    numeros = [10, 23, 45, 70, 11, 15]
    print(f"Lista: {numeros}")
    
    objetivo = 70
    resultado = busqueda_lineal(numeros, objetivo)
    print(f"Buscando {objetivo}: Índice {resultado}")
    
    objetivo = 100
    resultado = busqueda_lineal(numeros, objetivo)
    print(f"Buscando {objetivo}: Índice {resultado}")
