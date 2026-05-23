import math
import random

def funcion_objetivo(x):
    """
    Función a minimizar. 
    Ejemplo: f(x) = x^2 + 10*sin(x) (tiene muchos mínimos locales).
    """
    return x**2 + 10 * math.sin(x)

def simulated_annealing(inicio, temp_inicial, enfriamiento):
    """
    Algoritmo de Recocido Simulado.
    """
    actual = inicio
    valor_actual = funcion_objetivo(actual)
    mejor = actual
    valor_mejor = valor_actual
    
    temp = temp_inicial
    
    while temp > 0.01:
        # Generar un vecino aleatorio
        vecino = actual + random.uniform(-1, 1)
        valor_vecino = funcion_objetivo(vecino)
        
        # Diferencia de energía
        diff = valor_vecino - valor_actual
        
        # Si el vecino es mejor, o si la probabilidad lo permite (incluso si es peor)
        if diff < 0 or random.random() < math.exp(-diff / temp):
            actual = vecino
            valor_actual = valor_vecino
            
            if valor_actual < valor_mejor:
                mejor = actual
                valor_mejor = valor_actual
        
        # Enfriar
        temp *= enfriamiento
        
    return mejor, valor_mejor

if __name__ == "__main__":
    x_inicial = 10
    t_inicial = 100
    tasa_enfriamiento = 0.99
    
    mejor_x, mejor_valor = simulated_annealing(x_inicial, t_inicial, tasa_enfriamiento)
    
    print(f"Inicio en x = {x_inicial}")
    print(f"Mejor solución encontrada: x = {mejor_x:.4f}")
    print(f"Valor mínimo de la función: f(x) = {mejor_valor:.4f}")
