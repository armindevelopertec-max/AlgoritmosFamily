import random

def quicksort_las_vegas(lista):
    """
    Algoritmo de Las Vegas ejemplificado con QuickSort aleatorizado.
    Siempre retorna la lista ordenada correctamente.
    Usa el azar para elegir el pivote y evitar el peor caso de rendimiento.
    """
    if len(lista) <= 1:
        return lista
    
    # Elección aleatoria del pivote (característica de Las Vegas)
    pivote = random.choice(lista)
    
    izquierda = [x for x in lista if x < pivote]
    medio = [x for x in lista if x == pivote]
    derecha = [x for x in lista if x > pivote]
    
    return quicksort_las_vegas(izquierda) + medio + quicksort_las_vegas(derecha)

if __name__ == "__main__":
    # Generar una lista desordenada
    numeros = [random.randint(1, 100) for _ in range(10)]
    print(f"Original:   {numeros}")
    
    ordenados = quicksort_las_vegas(numeros)
    print(f"Ordenados:  {ordenados}")
    
    # Verificación de que siempre es correcto
    assert ordenados == sorted(numeros)
    print("\n¡Resultado garantizado (Las Vegas siempre acierta)!")
