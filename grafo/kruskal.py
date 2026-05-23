class UnionFind:
    def __init__(self, nodos):
        self.padre = {n: n for n in nodos}
        self.rango = {n: 0 for n in nodos}

    def find(self, n):
        if self.padre[n] == n:
            return n
        self.padre[n] = self.find(self.padre[n])
        return self.padre[n]

    def union(self, n1, n2):
        raiz1 = self.find(n1)
        raiz2 = self.find(n2)
        if raiz1 != raiz2:
            if self.rango[raiz1] > self.rango[raiz2]:
                self.padre[raiz2] = raiz1
            elif self.rango[raiz1] < self.rango[raiz2]:
                self.padre[raiz1] = raiz2
            else:
                self.padre[raiz2] = raiz1
                self.rango[raiz1] += 1
            return True
        return False

def kruskal(nodos, aristas):
    """
    Algoritmo de Kruskal.
    Encuentra el Árbol de Expansión Mínima (MST).
    aristas: lista de tuplas (peso, u, v)
    """
    mst = []
    uf = UnionFind(nodos)
    
    # Ordenar aristas por peso
    aristas_ordenadas = sorted(aristas)

    for peso, u, v in aristas_ordenadas:
        if uf.union(u, v):
            mst.append((u, v, peso))
    
    return mst

if __name__ == "__main__":
    nodos = ['A', 'B', 'C', 'D', 'E']
    aristas = [
        (1, 'A', 'B'),
        (3, 'A', 'C'),
        (3, 'B', 'C'),
        (6, 'B', 'D'),
        (4, 'C', 'D'),
        (2, 'C', 'E'),
        (5, 'D', 'E')
    ]

    resultado = kruskal(nodos, aristas)
    print("MST (Kruskal):")
    for u, v, peso in resultado:
        print(f"{u} - {v}: {peso}")
