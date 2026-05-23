def busqueda_binaria(lista, objetivo):
    """
    Busca un elemento en una lista ORDENADA dividiéndola a la mitad en cada paso.
    Retorna el índice del elemento si se encuentra, de lo contrario retorna -1.
    """
    izquierda = 0
    derecha = len(lista) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
            
    return -1

if __name__ == "__main__":
    # Pruebas (La lista DEBE estar ordenada)
    numeros = sorted([10, 23, 45, 70, 11, 15])
    print(f"Lista ordenada: {numeros}")
    
    objetivo = 23
    resultado = busqueda_binaria(numeros, objetivo)
    print(f"Buscando {objetivo}: Índice {resultado}")
    
    objetivo = 100
    resultado = busqueda_binaria(numeros, objetivo)
    print(f"Buscando {objetivo}: Índice {resultado}")
