import numpy as np

class Perceptron:
    def __init__(self, n_entradas, tasa_aprendizaje=0.1, epocas=100):
        self.pesos = np.zeros(n_entradas + 1) # +1 para el bias (sesgo)
        self.tasa_aprendizaje = tasa_aprendizaje
        self.epocas = epocas

    def activacion(self, x):
        # Función escalón: 1 si x >= 0, de lo contrario 0
        return 1 if x >= 0 else 0

    def predecir(self, entradas):
        suma_z = np.dot(entradas, self.pesos[1:]) + self.pesos[0]
        return self.activacion(suma_z)

    def entrenar(self, datos_entrenamiento, etiquetas):
        for _ in range(self.epocas):
            for entradas, etiqueta in zip(datos_entrenamiento, etiquetas):
                prediccion = self.predecir(entradas)
                error = etiqueta - prediccion
                # Actualizar pesos: w = w + tasa * error * entrada
                self.pesos[1:] += self.tasa_aprendizaje * error * entradas
                self.pesos[0] += self.tasa_aprendizaje * error # Actualizar bias

if __name__ == "__main__":
    # Simular una compuerta lógica AND
    # Entradas: [x1, x2] -> Etiqueta: x1 AND x2
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    y = np.array([0, 0, 0, 1])

    p = Perceptron(n_entradas=2)
    p.entrenar(X, y)

    print("Predicciones del Perceptrón para compuerta AND:")
    for entradas in X:
        print(f"Entrada {entradas} -> Predicción: {p.predecir(entradas)}")
