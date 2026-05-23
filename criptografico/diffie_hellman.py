def diffie_hellman():
    """
    Simulación del intercambio de claves Diffie-Hellman.
    Permite que dos partes generen un secreto compartido.
    """
    # Parámetros públicos (comúnmente números primos muy grandes)
    p = 23 # Un número primo (módulo)
    g = 5  # Una raíz primitiva (base)

    print(f"Parámetros públicos compartidos: p={p}, g={g}")

    # 1. Alicia elige un secreto privado 'a'
    a = 6
    A = pow(g, a, p) # Clave pública de Alicia: (g^a) % p
    print(f"Alicia envía su clave pública A: {A}")

    # 2. Beto elige un secreto privado 'b'
    b = 15
    B = pow(g, b, p) # Clave pública de Beto: (g^b) % p
    print(f"Beto envía su clave pública B: {B}")

    # 3. Cálculo del secreto compartido
    secreto_alicia = pow(B, a, p) # (B^a) % p
    secreto_beto = pow(A, b, p)   # (A^b) % p

    print(f"\nSecreto calculado por Alicia: {secreto_alicia}")
    print(f"Secreto calculado por Beto: {secreto_beto}")

    return secreto_alicia == secreto_beto

if __name__ == "__main__":
    exito = diffie_hellman()
    if exito:
        print("\n¡Éxito! Ambos tienen el mismo secreto compartido.")
