import numpy as np

class SVMLineal:
    def __init__(self, tasa_aprendizaje=0.001, lambda_param=0.01, n_iter=1000):
        self.lr = tasa_aprendizaje
        self.lambda_param = lambda_param
        self.n_iter = n_iter
        self.w = None
        self.b = None

    def entrenar(self, X, y):
        n_muestras, n_caracteristicas = X.shape
        # Etiquetas deben ser -1 o 1
        y_modificado = np.where(y <= 0, -1, 1)
        
        self.w = np.zeros(n_caracteristicas)
        self.b = 0

        for _ in range(self.n_iter):
            for idx, x_i in enumerate(X):
                # Condición de margen: y_i * (w*x_i - b) >= 1
                condicion = y_modificado[idx] * (np.dot(x_i, self.w) - self.b) >= 1
                
                if condicion:
                    self.w -= self.lr * (2 * self.lambda_param * self.w)
                else:
                    self.w -= self.lr * (2 * self.lambda_param * self.w - np.dot(x_i, y_modificado[idx]))
                    self.b -= self.lr * y_modificado[idx]

    def predecir(self, X):
        aproximacion = np.dot(X, self.w) - self.b
        return np.sign(aproximacion)

if __name__ == "__main__":
    # Datos simples: dos nubes de puntos separadas
    X = np.array([
        [1, 2], [2, 3], [3, 3],  # Clase 0
        [6, 7], [7, 8], [8, 8]   # Clase 1
    ])
    y = np.array([0, 0, 0, 1, 1, 1])

    modelo = SVMLineal()
    modelo.entrenar(X, y)

    print("Predicciones de la SVM:")
    test = np.array([[2, 2], [7, 7]])
    for t in test:
        p = modelo.predecir(t)
        clase = "Clase 1" if p > 0 else "Clase 0"
        print(f"Entrada {t} -> {clase}")
