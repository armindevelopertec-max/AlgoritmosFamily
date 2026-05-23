import hashlib

def sha256_hash(texto):
    """
    Genera un hash SHA-256 de una cadena de texto.
    En Python, usamos la librería estándar hashlib para esto por seguridad.
    """
    # Codificar el texto a bytes
    bytes_texto = texto.encode('utf-8')
    
    # Crear el objeto hash
    hash_obj = hashlib.sha256(bytes_texto)
    
    # Obtener la representación hexadecimal
    return hash_obj.hexdigest()

if __name__ == "__main__":
    datos = "Hola Mundo"
    print(f"Texto: {datos}")
    print(f"SHA-256: {sha256_hash(datos)}")
    
    # Demostración de integridad (Efecto avalancha)
    datos2 = "Hola mundo" # Solo cambió una letra de M a m
    print(f"\nTexto modificado: {datos2}")
    print(f"SHA-256: {sha256_hash(datos2)}")
