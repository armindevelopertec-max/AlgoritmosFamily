import heapq
from collections import Counter

class NodoHuffman:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.izquierda = None
        self.derecha = None

    def __lt__(self, otro):
        return self.freq < otro.freq

def construir_arbol(texto):
    frecuencias = Counter(texto)
    prioridad = [NodoHuffman(char, freq) for char, freq in frecuencias.items()]
    heapq.heapify(prioridad)

    while len(prioridad) > 1:
        izq = heapq.heappop(prioridad)
        der = heapq.heappop(prioridad)
        unido = NodoHuffman(None, izq.freq + der.freq)
        unido.izquierda = izq
        unido.derecha = der
        heapq.heappush(prioridad, unido)

    return prioridad[0]

def generar_codigos(nodo, prefijo="", codigos={}):
    if nodo:
        if nodo.char is not None:
            codigos[nodo.char] = prefijo
        generar_codigos(nodo.izquierda, prefijo + "0", codigos)
        generar_codigos(nodo.derecha, prefijo + "1", codigos)
    return codigos

def comprimir_huffman(texto):
    if not texto:
        return "", None
    
    raiz = construir_arbol(texto)
    codigos = generar_codigos(raiz)
    texto_comprimido = "".join([codigos[char] for char in texto])
    return texto_comprimido, codigos

if __name__ == "__main__":
    mensaje = "banana"
    comprimido, tabla = comprimir_huffman(mensaje)
    
    print(f"Mensaje original: {mensaje}")
    print(f"Tabla de códigos: {tabla}")
    print(f"Mensaje comprimido (bits): {comprimido}")
    print(f"Ahorro estimado: {100 - (len(comprimido) / (len(mensaje) * 8) * 100):.2f}%")
