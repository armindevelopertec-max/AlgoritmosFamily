import heapq

class Nodo:
    def __init__(self, posicion, padre=None):
        self.posicion = posicion
        self.padre = padre
        self.g = 0  # Costo desde el inicio
        self.h = 0  # Heurística (estimación al destino)
        self.f = 0  # Costo total (g + h)

    def __lt__(self, otro):
        return self.f < otro.f

def heuristica(a, b):
    # Distancia Manhattan
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_star(laberinto, inicio, fin):
    nodo_inicio = Nodo(inicio)
    nodo_fin = Nodo(fin)

    lista_abierta = []
    lista_cerrada = set()

    heapq.heappush(lista_abierta, nodo_inicio)

    while lista_abierta:
        nodo_actual = heapq.heappop(lista_abierta)
        lista_cerrada.add(nodo_actual.posicion)

        # Si llegamos al destino, reconstruir el camino
        if nodo_actual.posicion == nodo_fin.posicion:
            camino = []
            actual = nodo_actual
            while actual:
                camino.append(actual.posicion)
                actual = actual.padre
            return camino[::-1]

        # Generar hijos (vecinos: arriba, abajo, izquierda, derecha)
        (x, y) = nodo_actual.posicion
        for nueva_posicion in [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]:
            
            # Verificar límites
            if (nueva_posicion[0] < 0 or nueva_posicion[0] >= len(laberinto) or 
                nueva_posicion[1] < 0 or nueva_posicion[1] >= len(laberinto[0])):
                continue

            # Verificar si es pared (1)
            if laberinto[nueva_posicion[0]][nueva_posicion[1]] == 1:
                continue

            if nueva_posicion in lista_cerrada:
                continue

            hijo = Nodo(nueva_posicion, nodo_actual)
            hijo.g = nodo_actual.g + 1
            hijo.h = heuristica(hijo.posicion, nodo_fin.posicion)
            hijo.f = hijo.g + hijo.h

            # Si ya está en la lista abierta con un costo menor, ignorar
            if any(abierto for abierto in lista_abierta if hijo.posicion == abierto.posicion and hijo.g > abierto.g):
                continue

            heapq.heappush(lista_abierta, hijo)

    return None

if __name__ == "__main__":
    # 0 = Libre, 1 = Obstáculo
    laberinto = [
        [0, 0, 0, 0, 1, 0],
        [0, 1, 1, 0, 1, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 1, 1, 1, 1, 0],
        [0, 0, 0, 0, 0, 0]
    ]

    inicio = (0, 0)
    fin = (4, 5)

    camino = a_star(laberinto, inicio, fin)

    if camino:
        print(f"Camino encontrado: {camino}")
        # Visualización simple
        for r in range(len(laberinto)):
            fila = ""
            for c in range(len(laberinto[0])):
                if (r, c) == inicio: fila += "S "
                elif (r, c) == fin: fila += "E "
                elif (r, c) in camino: fila += "* "
                elif laberinto[r][c] == 1: fila += "# "
                else: fila += ". "
            print(fila)
    else:
        print("No se encontró camino.")
