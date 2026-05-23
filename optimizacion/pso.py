import random

class Particula:
    def __init__(self, dimensiones):
        self.posicion = [random.uniform(-5, 5) for _ in range(dimensiones)]
        self.velocidad = [random.uniform(-1, 1) for _ in range(dimensiones)]
        self.mejor_posicion = list(self.posicion)
        self.mejor_valor = float('inf')

def funcion_objetivo(x):
    # Función Esfera: f(x, y) = x^2 + y^2 (Mínimo en 0,0)
    return sum(v**2 for v in x)

def pso(n_particulas, dimensiones, iteraciones):
    particulas = [Particula(dimensiones) for _ in range(n_particulas)]
    mejor_global_pos = None
    mejor_global_valor = float('inf')

    # Parámetros de comportamiento
    W = 0.5  # Inercia
    C1 = 1.5 # Cognitivo (hacia su mejor posición)
    C2 = 1.5 # Social (hacia el mejor global)

    for _ in range(iteraciones):
        for p in particulas:
            valor = funcion_objetivo(p.posicion)
            
            # Actualizar mejor personal
            if valor < p.mejor_valor:
                p.mejor_valor = valor
                p.mejor_posicion = list(p.posicion)
            
            # Actualizar mejor global
            if valor < mejor_global_valor:
                mejor_global_valor = valor
                mejor_global_pos = list(p.posicion)

        # Mover partículas
        for p in particulas:
            for i in range(dimensiones):
                r1, r2 = random.random(), random.random()
                
                # Fórmula de velocidad
                p.velocidad[i] = (W * p.velocidad[i] + 
                                  C1 * r1 * (p.mejor_posicion[i] - p.posicion[i]) +
                                  C2 * r2 * (mejor_global_pos[i] - p.posicion[i]))
                
                # Actualizar posición
                p.posicion[i] += p.velocidad[i]

    return mejor_global_pos, mejor_global_valor

if __name__ == "__main__":
    pos, valor = pso(n_particulas=30, dimensiones=2, iteraciones=100)
    print(f"Mejor posición encontrada (x, y): {pos}")
    print(f"Mínimo valor encontrado: {valor:.6f}")
