import numpy as np

class Simplex:
    def __init__(self, c, A, b):
        """
        Maximizar z = c^T * x
        Sujeto a: A * x <= b, x >= 0
        """
        self.c = np.array(c, dtype=float)
        self.A = np.array(A, dtype=float)
        self.b = np.array(b, dtype=float)
        
        self.n_vars = len(c)
        self.n_constraints = len(b)
        
        # Crear la tabla inicial (Aumentada con variables de holgura)
        # [ A | I | b ]
        # [ -c| 0 | 0 ]
        self.tabla = np.zeros((self.n_constraints + 1, self.n_vars + self.n_constraints + 1))
        self.tabla[:self.n_constraints, :self.n_vars] = self.A
        self.tabla[:self.n_constraints, self.n_vars:self.n_vars+self.n_constraints] = np.eye(self.n_constraints)
        self.tabla[:self.n_constraints, -1] = self.b
        self.tabla[-1, :self.n_vars] = -self.c

    def resolver(self):
        while np.any(self.tabla[-1, :-1] < 0):
            # 1. Encontrar columna pivote (la más negativa en la fila objetivo)
            col_pivote = np.argmin(self.tabla[-1, :-1])
            
            # 2. Encontrar fila pivote (prueba de razón mínima)
            restricciones = self.tabla[:-1, col_pivote]
            razones = []
            for i in range(len(restricciones)):
                if restricciones[i] > 0:
                    razones.append(self.tabla[i, -1] / restricciones[i])
                else:
                    razones.append(float('inf'))
            
            fila_pivote = np.argmin(razones)
            
            if razones[fila_pivote] == float('inf'):
                return "Problema no acotado"
            
            # 3. Pivotar
            valor_pivote = self.tabla[fila_pivote, col_pivote]
            self.tabla[fila_pivote, :] /= valor_pivote
            
            for i in range(len(self.tabla)):
                if i != fila_pivote:
                    auto_valor = self.tabla[i, col_pivote]
                    self.tabla[i, :] -= auto_valor * self.tabla[fila_pivote, :]
        
        return self.tabla[-1, -1] # Valor máximo de Z

if __name__ == "__main__":
    # Ejemplo: Maximizar Z = 3x + 2y
    # Sujeto a:
    # 2x + y <= 18
    # 2x + 3y <= 42
    # 3x + y <= 24
    
    c = [3, 2]
    A = [[2, 1], [2, 3], [3, 1]]
    b = [18, 42, 24]
    
    solver = Simplex(c, A, b)
    resultado = solver.resolver()
    
    print(f"Maximizar Z = 3x + 2y")
    print(f"Resultado óptimo (Z): {resultado}")
