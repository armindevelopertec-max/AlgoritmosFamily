import math
import random

def grover_simulacion_clasica(lista, objetivo):
    """
    Simulación clásica de la lógica del Algoritmo de Grover.
    En computación cuántica, Grover encuentra un elemento en O(sqrt(N)).
    Aquí simulamos el concepto de 'amplificación de amplitud'.
    """
    n = len(lista)
    # Inicializar amplitudes uniformes (cada elemento tiene la misma probabilidad)
    amplitudes = [1/math.sqrt(n)] * n
    
    # Número óptimo de iteraciones en Grover real: pi/4 * sqrt(n)
    iteraciones = int(math.pi / 4 * math.sqrt(n))
    
    print(f"Buscando '{objetivo}' en una lista de {n} elementos.")
    print(f"Iteraciones calculadas: {iteraciones}\n")

    for i in range(iteraciones):
        # 1. ORÁCULO: Invertir el signo del elemento objetivo
        for j in range(n):
            if lista[j] == objetivo:
                amplitudes[j] *= -1
        
        # 2. DIFUSIÓN: Reflejar sobre la media
        media = sum(amplitudes) / n
        for j in range(n):
            amplitudes[j] = 2 * media - amplitudes[j]
            
        # Mostrar progreso (probabilidad = amplitud al cuadrado)
        prob_exito = amplitudes[lista.index(objetivo)]**2
        print(f"Iteración {i+1}: Probabilidad de éxito = {prob_exito:.4f}")

    # Resultado final
    probabilidades = [a**2 for a in amplitudes]
    indice_max = probabilidades.index(max(probabilidades))
    
    return lista[indice_max], probabilidades[indice_max]

if __name__ == "__main__":
    base_datos = ["id_0", "id_1", "id_2", "id_3", "id_4", "id_5", "id_6", "id_7"]
    objetivo = "id_5"
    
    encontrado, prob = grover_simulacion_clasica(base_datos, objetivo)
    print(f"\nResultado de la simulación: '{encontrado}' con {prob*100:.2f}% de probabilidad.")
