def criba_eratostenes(n):
    """
    Encuentra todos los números primos hasta n usando la Criba de Eratóstenes.
    """
    primos = [True] * (n + 1)
    primos[0] = primos[1] = False
    
    for p in range(2, int(n**0.5) + 1):
        if primos[p]:
            for i in range(p * p, n + 1, p):
                primos[i] = False
                
    return [p for p, es_primo in enumerate(primos) if es_primo]

if __name__ == "__main__":
    limite = 50
    resultado = criba_eratostenes(limite)
    print(f"Números primos hasta {limite}: {resultado}")
