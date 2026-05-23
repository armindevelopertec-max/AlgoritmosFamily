def exponenciacion_rapida(base, exp):
    """
    Calcula base^exp de forma eficiente en O(log exp).
    """
    resultado = 1
    while exp > 0:
        # Si el exponente es impar, multiplicamos el resultado por la base actual
        if exp % 2 == 1:
            resultado *= base
        # Elevamos la base al cuadrado y dividimos el exponente por 2
        base *= base
        exp //= 2
    return resultado

if __name__ == "__main__":
    base, exp = 2, 10
    resultado = exponenciacion_rapida(base, exp)
    print(f"{base} elevado a {exp} es: {resultado}")
