def aes_conceptual_step(bloque, clave):
    """
    Simulación simplificada de una ronda de cifrado por bloques (tipo AES).
    AES real usa transformaciones matemáticas complejas, aquí mostramos la lógica:
    1. SubBytes (Confusión)
    2. ShiftRows (Difusión)
    3. AddRoundKey (Seguridad)
    """
    # 1. Sustitución simple (Confusión - imitando S-Box)
    substitucion = [ (x + 3) % 256 for x in bloque ]
    
    # 2. Permutación simple (Difusión - imitando ShiftRows)
    difusion = substitucion[1:] + substitucion[:1]
    
    # 3. XOR con la clave de ronda
    resultado = [ b ^ clave for b in difusion ]
    
    return resultado

if __name__ == "__main__":
    # Representamos un bloque de datos de 4 bytes (AES real usa 16 bytes)
    mensaje = [72, 111, 108, 97] # "Hola" en ASCII
    clave_ronda = 42
    
    print(f"Bloque original: {mensaje}")
    
    cifrado = aes_conceptual_step(mensaje, clave_ronda)
    print(f"Bloque tras una ronda conceptual: {cifrado}")
    
    # El descifrado haría los pasos a la inversa
    print("\nNota: AES real repite estos pasos (y otros más complejos) durante 10, 12 o 14 rondas.")
