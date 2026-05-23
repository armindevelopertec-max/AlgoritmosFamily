def rle_encode(datos):
    """
    Compresión Run-Length Encoding.
    Ejemplo: AAAABBBCC -> A4B3C2
    """
    if not datos:
        return ""

    resultado = ""
    caracter_actual = datos[0]
    contador = 1

    for i in range(1, len(datos)):
        if datos[i] == caracter_actual:
            contador += 1
        else:
            resultado += f"{caracter_actual}{contador}"
            caracter_actual = datos[i]
            contador = 1
            
    resultado += f"{caracter_actual}{contador}"
    return resultado

def rle_decode(datos_comprimidos):
    resultado = ""
    for i in range(0, len(datos_comprimidos), 2):
        char = datos_comprimidos[i]
        count = int(datos_comprimidos[i+1])
        resultado += char * count
    return resultado

if __name__ == "__main__":
    mensaje = "WWWWWWAAAAAAARRRRRRRRRRTTT"
    comprimido = rle_encode(mensaje)
    
    print(f"Original:   {mensaje} (Longitud: {len(mensaje)})")
    print(f"Comprimido: {comprimido} (Longitud: {len(comprimido)})")
    
    # Nota: RLE es ineficiente si no hay repeticiones seguidas
    mensaje_malo = "ABCDE"
    print(f"\nCaso ineficiente: {mensaje_malo} -> {rle_encode(mensaje_malo)}")
