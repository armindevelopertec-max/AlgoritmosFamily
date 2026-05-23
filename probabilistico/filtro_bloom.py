import hashlib

class FiltroBloom:
    def __init__(self, tamaño, n_hashes):
        """
        tamaño: número de bits en el filtro.
        n_hashes: número de funciones hash a utilizar.
        """
        self.tamaño = tamaño
        self.n_hashes = n_hashes
        self.bit_array = [0] * tamaño

    def _hash(self, item, i):
        """Genera un índice para el bit_array usando SHA-256 y un 'salt' i."""
        m = hashlib.sha256(f"{item}{i}".encode())
        return int(m.hexdigest(), 16) % self.tamaño

    def agregar(self, item):
        for i in range(self.n_hashes):
            indice = self._hash(item, i)
            self.bit_array[indice] = 1

    def contiene(self, item):
        for i in range(self.n_hashes):
            indice = self._hash(item, i)
            if self.bit_array[indice] == 0:
                return False # Definitivamente no está
        return True # Posiblemente está (puede haber falsos positivos)

if __name__ == "__main__":
    filtro = FiltroBloom(100, 3)
    
    elementos = ["python", "algoritmo", "probabilistico"]
    for e in elementos:
        filtro.agregar(e)

    pruebas = ["python", "java", "algoritmo", "codigo"]
    print("Pruebas del Filtro de Bloom:")
    for p in pruebas:
        resultado = "Está (posiblemente)" if filtro.contiene(p) else "No está (definitivamente)"
        print(f"'{p}': {resultado}")
