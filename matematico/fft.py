import cmath

def fft(x):
    """
    Una implementación recursiva de la FFT (Algoritmo de Cooley-Tukey).
    La longitud de la lista de entrada debe ser una potencia de 2.
    """
    n = len(x)
    if n <= 1:
        return x
    
    # Dividir en elementos de índice par e impar
    pares = fft(x[0::2])
    impares = fft(x[1::2])
    
    # Combinar
    T = [cmath.exp(-2j * cmath.pi * k / n) * impares[k] for k in range(n // 2)]
    return [pares[k] + T[k] for k in range(n // 2)] + \
           [pares[k] - T[k] for k in range(n // 2)]

if __name__ == "__main__":
    # Ejemplo de señal: Una onda simple
    # Debe ser potencia de 2: 2, 4, 8, 16...
    señal = [1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0]
    
    resultado = fft(señal)
    
    print("Resultado de la FFT (Magnitud):")
    for i, complex_num in enumerate(resultado):
        magnitud = abs(complex_num)
        print(f"Frecuencia {i}: {magnitud:.4f}")
