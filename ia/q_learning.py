import numpy as np
import random

class MundoGrid:
    def __init__(self, tamaño=4):
        self.tamaño = tamaño
        self.estado_agente = (0, 0)
        self.objetivo = (tamaño - 1, tamaño - 1)
        self.obstaculos = [(1, 1), (2, 2), (1, 2)]
        
    def reset(self):
        self.estado_agente = (0, 0)
        return self.estado_agente

    def paso(self, accion):
        # Acciones: 0=Arriba, 1=Abajo, 2=Izquierda, 3=Derecha
        r, c = self.estado_agente
        if accion == 0: r = max(0, r - 1)
        elif accion == 1: r = min(self.tamaño - 1, r + 1)
        elif accion == 2: c = max(0, c - 1)
        elif accion == 3: c = min(self.tamaño - 1, c + 1)
        
        nueva_pos = (r, c)
        
        # Calcular recompensa
        if nueva_pos == self.objetivo:
            recompensa = 10
            terminado = True
        elif nueva_pos in self.obstaculos:
            recompensa = -5
            terminado = False
        else:
            recompensa = -1 # Penalización por tiempo
            terminado = False
            
        self.estado_agente = nueva_pos
        return nueva_pos, recompensa, terminado

def entrenar_q_learning(mundo, epocas=500):
    # Inicializar Q-Table: [Filas, Columnas, Acciones]
    q_table = np.zeros((mundo.tamaño, mundo.tamaño, 4))
    
    alfa = 0.1    # Tasa de aprendizaje
    gamma = 0.9   # Factor de descuento (importancia de recompensas futuras)
    epsilon = 0.1 # Tasa de exploración
    
    for _ in range(epocas):
        estado = mundo.reset()
        terminado = False
        
        while not terminado:
            r, c = estado
            # Decidir acción: Exploración vs Explotación
            if random.random() < epsilon:
                accion = random.randint(0, 3)
            else:
                accion = np.argmax(q_table[r, c])
            
            nuevo_estado, recompensa, terminado = mundo.paso(accion)
            nr, nc = nuevo_estado
            
            # Actualizar Q-Value usando la ecuación de Bellman
            mejor_futuro_q = np.max(q_table[nr, nc])
            q_table[r, c, accion] += alfa * (recompensa + gamma * mejor_futuro_q - q_table[r, c, accion])
            
            estado = nuevo_estado
            
    return q_table

if __name__ == "__main__":
    mundo = MundoGrid(4)
    q_table = entrenar_q_learning(mundo)
    
    print("Agente entrenado. Camino sugerido:")
    estado = mundo.reset()
    camino = [estado]
    terminado = False
    while not terminado and len(camino) < 20:
        r, c = estado
        accion = np.argmax(q_table[r, c])
        estado, _, terminado = mundo.paso(accion)
        camino.append(estado)
    
    print(f"Ruta: {camino}")
    if terminado: print("¡Objetivo alcanzado!")
