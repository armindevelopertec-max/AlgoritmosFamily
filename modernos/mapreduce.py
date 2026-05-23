from collections import defaultdict

def map_function(documento):
    """Fase Map: Emite pares (palabra, 1)"""
    palabras = documento.lower().split()
    return [(palabra, 1) for palabra in palabras]

def reduce_function(palabra, conteos):
    """Fase Reduce: Suma los conteos de una palabra"""
    return (palabra, sum(conteos))

def simular_mapreduce(datos):
    """Simulación simplificada del flujo MapReduce."""
    
    # 1. Fase MAP
    resultados_intermedios = []
    for doc in datos:
        resultados_intermedios.extend(map_function(doc))
        
    # 2. SHUFFLE (Agrupar por llave)
    grupos = defaultdict(list)
    for palabra, valor in resultados_intermedios:
        grupos[palabra].append(valor)
        
    # 3. Fase REDUCE
    resultado_final = []
    for palabra, conteos in grupos.items():
        resultado_final.append(reduce_function(palabra, conteos))
        
    return resultado_final

if __name__ == "__main__":
    corpus = [
        "Big Data es masivo",
        "MapReduce es parte de Big Data",
        "Aprender algoritmos es importante"
    ]
    
    print("Ejecutando MapReduce (Word Count)...")
    conteo = simular_mapreduce(corpus)
    
    for palabra, total in sorted(conteo, key=lambda x: x[1], reverse=True):
        print(f"'{palabra}': {total}")
