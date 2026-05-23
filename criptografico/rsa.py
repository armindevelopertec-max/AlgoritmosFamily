import random

def mcd(a, b):
    while b:
        a, b = b, a % b
    return a

def inverso_modular(e, phi):
    d_old, d_new = 0, 1
    r_old, r_new = phi, e
    while r_new > 0:
        cociente = r_old // r_new
        d_old, d_new = d_new, d_old - cociente * d_new
        r_old, r_new = r_new, r_old - cociente * r_new
    return d_old % phi

def generar_claves():
    # Usamos primos pequeños para el ejemplo educativo
    p = 61
    q = 53
    n = p * q
    phi = (p - 1) * (q - 1)

    e = 65537 # Valor común para e
    d = inverso_modular(e, phi)
    
    return (e, n), (d, n) # Clave pública, Clave privada

def cifrar(mensaje, clave_publica):
    e, n = clave_publica
    # Convertir cada caracter a número y aplicar (m^e) % n
    return [pow(ord(char), e, n) for char in mensaje]

def descifrar(mensaje_cifrado, clave_privada):
    d, n = clave_privada
    # Aplicar (c^d) % n y convertir de vuelta a caracter
    return "".join([chr(pow(char, d, n)) for char in mensaje_cifrado])

if __name__ == "__main__":
    publica, privada = generar_claves()
    print(f"Clave Pública: {publica}")
    print(f"Clave Privada: {privada}")

    mensaje = "Hola RSA"
    print(f"\nMensaje original: {mensaje}")

    cifrado = cifrar(mensaje, publica)
    print(f"Cifrado: {cifrado}")

    descifrado = descifrar(cifrado, privada)
    print(f"Descifrado: {descifrado}")
