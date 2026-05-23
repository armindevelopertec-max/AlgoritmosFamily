import numpy as np

def softmax(x):
    e_x = np.exp(x - np.max(x))
    return e_x / e_x.sum(axis=-1, keepdims=True)

def auto_atencion_simplificada(entradas):
    """
    Simulación del mecanismo de Auto-Atención (Self-Attention).
    entradas: Matriz de vectores de palabras (embeddings)
    """
    # En un Transformer real, estas matrices se aprenden. 
    # Aquí usamos proyecciones simples para ilustrar el concepto.
    Wq = np.eye(entradas.shape[1]) # Query
    Wk = np.eye(entradas.shape[1]) # Key
    Wv = np.eye(entradas.shape[1]) # Value

    # 1. Generar Q, K, V
    Q = np.dot(entradas, Wq)
    K = np.dot(entradas, Wk)
    V = np.dot(entradas, Wv)

    # 2. Calcular puntuaciones de atención (Similitud Q y K)
    # score = (Q * K^T) / sqrt(dk)
    dk = Q.shape[1]
    puntuaciones = np.dot(Q, K.T) / np.sqrt(dk)

    # 3. Normalizar con Softmax (Probabilidades de atención)
    pesos_atencion = softmax(puntuaciones)

    # 4. Salida: Suma ponderada de los valores V
    salida = np.dot(pesos_atencion, V)

    return salida, pesos_atencion

if __name__ == "__main__":
    # Representación de 3 palabras, cada una con un vector de 4 dimensiones
    # Ejemplo: "El gato corre"
    palabras = np.array([
        [1, 0, 0, 0], # El
        [0, 1, 0, 0], # gato
        [0, 0, 1, 0]  # corre
    ])

    salida, pesos = auto_atencion_simplificada(palabras)

    print("Pesos de Atención (¿Cuánto se enfoca cada palabra en las otras?):")
    print(pesos)
    print("\nSalida contextualizada (Los vectores ahora 'saben' de sus vecinos):")
    print(salida)
