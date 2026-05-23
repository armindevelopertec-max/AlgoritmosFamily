import random

def estimar_pi(n_puntos):
    """
    Algoritmo de Monte Carlo para estimar el valor de Pi.
    Simula el lanzamiento de puntos aleatorios en un cuadrado de 1x1.
    """
    puntos_dentro_circulo = 0

    for _ in range(n_puntos):
        # Generar coordenadas x e y aleatorias entre 0 y 1
        x = random.uniform(0, 1)
        y = random.uniform(0, 1)

        # Verificar si el punto está dentro del círculo unidad (x^2 + y^2 <= 1)
        distancia = x**2 + y**2
        if distancia <= 1:
            puntos_dentro_circulo += 1

    # Pi es aproximadamente 4 * (puntos_dentro / puntos_totales)
    return 4 * puntos_dentro_circulo / n_puntos

if __name__ == "__main__":
    intentos = [1000, 10000, 100000, 1000000]
    print("Estimación de Pi usando el método de Monte Carlo:")
    for n in intentos:
        pi_estimado = estimar_pi(n)
        error = abs(pi_estimado - 3.1415926535)
        print(f"Con {n:7} puntos: {pi_estimado:.6f} (Error: {error:.6f})")
