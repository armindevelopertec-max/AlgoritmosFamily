def mcd_euclides(a, b):
    """
    Calcula el Máximo Común Divisor (MCD) usando el algoritmo de Euclides.
    """
    while b:
        a, b = b, a % b
    return a

if __name__ == "__main__":
    num1, num2 = 48, 18
    resultado = mcd_euclides(num1, num2)
    print(f"El MCD de {num1} y {num2} es: {resultado}")
