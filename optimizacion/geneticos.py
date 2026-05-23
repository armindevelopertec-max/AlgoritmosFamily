import random
import string

# Configuración del algoritmo
OBJETIVO = "ALGORITMO GENETICO"
POBLACION_TAM = 100
TASA_MUTACION = 0.01
CARACTERES = string.ascii_uppercase + " "

class Individuo:
    def __init__(self, genes):
        self.genes = genes
        self.fitness = self.calcular_fitness()

    def calcular_fitness(self):
        # El fitness es el número de caracteres que coinciden con el objetivo
        puntuacion = 0
        for i in range(len(OBJETIVO)):
            if self.genes[i] == OBJETIVO[i]:
                puntuacion += 1
        return puntuacion

def crear_individuo():
    genes = [random.choice(CARACTERES) for _ in range(len(OBJETIVO))]
    return Individuo(genes)

def cruzar(padre1, padre2):
    # Punto de cruce aleatorio
    punto = random.randint(0, len(OBJETIVO) - 1)
    hijo_genes = padre1.genes[:punto] + padre2.genes[punto:]
    
    # Mutación
    for i in range(len(hijo_genes)):
        if random.random() < TASA_MUTACION:
            hijo_genes[i] = random.choice(CARACTERES)
            
    return Individuo(hijo_genes)

if __name__ == "__main__":
    poblacion = [crear_individuo() for _ in range(POBLACION_TAM)]
    generacion = 0
    encontrado = False

    while not encontrado:
        # Ordenar población por fitness (mejor primero)
        poblacion.sort(key=lambda x: x.fitness, reverse=True)

        if poblacion[0].fitness == len(OBJETIVO):
            encontrado = True
            break

        print(f"Gen: {generacion:3} | Mejor: {''.join(poblacion[0].genes)} | Fitness: {poblacion[0].fitness}")

        # Crear nueva generación
        nueva_generacion = []
        
        # Elitismo: Mantener el 10% mejor
        elite = int(0.1 * POBLACION_TAM)
        nueva_generacion.extend(poblacion[:elite])

        # Completar el resto mediante cruce
        for _ in range(POBLACION_TAM - elite):
            padre1 = random.choice(poblacion[:50]) # Selección de los mejores 50
            padre2 = random.choice(poblacion[:50])
            hijo = cruzar(padre1, padre2)
            nueva_generacion.append(hijo)

        poblacion = nueva_generacion
        generacion += 1

    print(f"\n¡Objetivo alcanzado en la generación {generacion}!")
    print(f"Resultado final: {''.join(poblacion[0].genes)}")
