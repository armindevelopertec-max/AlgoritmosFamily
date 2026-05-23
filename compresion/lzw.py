def lzw_compress(uncompressed):
    """Comprime una cadena de texto usando el algoritmo LZW."""
    # Inicializar el diccionario con caracteres ASCII individuales
    dict_size = 256
    dictionary = {chr(i): i for i in range(dict_size)}

    w = ""
    result = []
    for c in uncompressed:
        wc = w + c
        if wc in dictionary:
            w = wc
        else:
            result.append(dictionary[w])
            # Añadir wc al diccionario
            dictionary[wc] = dict_size
            dict_size += 1
            w = c

    # Añadir el último código para w
    if w:
        result.append(dictionary[w])
    return result

def lzw_decompress(compressed):
    """Descomprime una lista de códigos LZW."""
    from io import StringIO

    # Inicializar el diccionario
    dict_size = 256
    dictionary = {i: chr(i) for i in range(dict_size)}

    result = StringIO()
    w = chr(compressed.pop(0))
    result.write(w)
    
    for k in compressed:
        if k in dictionary:
            entry = dictionary[k]
        elif k == dict_size:
            entry = w + w[0]
        else:
            raise ValueError(f"Código comprimido erróneo: {k}")

        result.write(entry)

        # Añadir w + entry[0] al diccionario
        dictionary[dict_size] = w + entry[0]
        dict_size += 1

        w = entry
    return result.getvalue()

if __name__ == "__main__":
    texto = "TOBEORNOTTOBEORTOBEORNOT"
    comprimido = lzw_compress(texto)
    
    print(f"Original:    {texto}")
    print(f"Comprimido:  {comprimido}")
    
    descomprimido = lzw_decompress(comprimido[:]) # Copia para no vaciar lista original
    print(f"Descomprimido: {descomprimido}")
    
    print(f"\nLongitud original: {len(texto)}")
    print(f"Número de códigos: {len(comprimido)}")
    print(f"Ahorro de espacio: {100 - (len(comprimido)/len(texto)*100):.2f}%")
