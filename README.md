# Algorith-Family: La Biblioteca de Algoritmos

Bienvenido a **Algorith-Family**, una biblioteca educativa que explora las familias de algoritmos más influyentes de la informática y cómo se combinan para crear los "motores" que mueven el mundo moderno.

---

## 🧐 ¿Qué es un Algoritmo?
Un algoritmo es una secuencia lógica, finita y definida de pasos destinados a resolver un problema o realizar una tarea. En computación, son las "recetas" que le dicen a la máquina exactamente qué hacer con los datos para obtener un resultado.

---

## 📂 Familias de Algoritmos
Este proyecto organiza los algoritmos en 10 familias fundamentales. Cada familia tiene una "personalidad" y un propósito distinto:

### 1. Búsqueda
Encuentran elementos específicos dentro de una estructura.
- **Lineal/Binaria:** Para listas.
- **DFS/BFS:** Para explorar mundos o redes.
- **A*:** El estándar para navegación inteligente.

### 2. Ordenamiento
Organizan datos bajo un criterio. Son la base de la eficiencia, ya que los datos ordenados son mucho más fáciles de buscar y procesar (Ej: Quick Sort, Merge Sort).

### 3. Grafos
Modelan relaciones entre objetos (nodos y aristas). Se usan para redes sociales, rutas de transporte y conectividad de internet (Ej: Dijkstra para la ruta más corta).

### 4. Matemáticos
Resuelven problemas numéricos complejos, desde encontrar números primos hasta procesar señales digitales con la **FFT**.

### 5. Criptográficos
Protegen la información. Se dividen en cifrado (ocultar datos), hashing (verificar integridad) e intercambio de claves (Ej: RSA, SHA-256).

### 6. Compresión
Reducen el tamaño de los datos sin perder información (o perdiendo la mínima posible). Permiten que el streaming y la web sean rápidos (Ej: Huffman, LZW).

### 7. Probabilísticos
Usan el azar para ganar velocidad. A veces no dan una respuesta exacta, pero son increíblemente rápidos para Big Data (Ej: Filtro de Bloom, Monte Carlo).

### 8. Optimización
Buscan la "mejor solución" entre millones de opciones. Son ideales para logística, diseño industrial y economía (Ej: Algoritmos Genéticos, Simplex).

### 9. Inteligencia Artificial (IA)
Algoritmos que "aprenden" de los datos. No se les programa la solución, sino las reglas para que ellos mismos la encuentren (Ej: Redes Neuronales, Q-Learning).

### 10. Modernos
Algoritmos que definen nuestra era. Procesan Big Data (MapReduce), dan relevancia a la web (PageRank) o exploran la computación cuántica (Grover).

---

## ⚙️ Motores (Engines): El Poder de la Combinación
Un motor tecnológico no es un solo algoritmo; es la **sinergia de varias familias**.

- **Google Search:** Es un motor que combina **Grafos** (PageRank) + **Búsqueda** (Crawlers) + **IA** (NLP).
- **Unreal Engine:** Es un motor de juegos que une **Matemáticos** (Física) + **Búsqueda** (Pathfinding) + **IA** (Comportamiento).
- **Netflix:** Es un motor de recomendación que usa **IA** (Clustering) + **Probabilísticos** (Filtros).

---

## 🚀 Estructura del Proyecto y Análisis Técnico

Cada carpeta contiene implementaciones en Python. A continuación, se detalla el análisis de rendimiento (**Notación Big O**) y los criterios de uso para cada familia.

### 📊 Tabla Comparativa de Rendimiento

| Familia | Algoritmo | Complejidad Temporal (Promedio) | Complejidad Espacial | ¿Cuándo usarlo? |
| :--- | :--- | :--- | :--- | :--- |
| **Búsqueda** | Binaria | O(log n) | O(1) | Listas ya ordenadas. Muy rápido. |
| | Lineal | O(n) | O(1) | Listas pequeñas o desordenadas. |
| | A* | O(E) | O(V) | Navegación con obstáculos (GPS). |
| **Ordenamiento** | Quick Sort | O(n log n) | O(log n) | El más rápido en la práctica general. |
| | Merge Sort | O(n log n) | O(n) | Si necesitas estabilidad y orden predecible. |
| | Bubble Sort | O(n²) | O(1) | Solo para fines educativos o listas diminutas. |
| **Grafos** | Dijkstra | O((V+E) log V) | O(V) | Caminos cortos con pesos positivos. |
| | Bellman-Ford | O(VE) | O(V) | Si hay pesos negativos o ciclos. |
| **IA** | Perceptrón | O(épocas * n) | O(w) | Clasificación lineal simple. |
| **Compresión** | LZW | Variable | O(Diccionario) | Datos con patrones de repetición largos. |

---

## 🔬 Conceptos de Ingeniería: Rendimiento y Escalabilidad

## 🔬 Guía Maestra de Rendimiento y Escalabilidad

El rendimiento no se mide en milisegundos, sino en **Escalabilidad**. La notación Big O describe cómo se comporta un algoritmo cuando los datos crecen masivamente.

### 1. Jerarquía de Eficiencia (Big O)

| Notación | Nombre | Escalabilidad | Operaciones para $n=10$ | $n=1,000$ | $n=1,000,000$ | Ejemplo |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **O(1)** | Constante | Perfecta | 1 | 1 | 1 | Acceso a un índice de Array |
| **O(log n)** | Logarítmica | Excelente | ~3 | ~10 | ~20 | Búsqueda Binaria |
| **O(n)** | Lineal | Buena | 10 | 1,000 | 1,000,000 | Búsqueda Lineal |
| **O(n log n)** | Cuasilineal | Óptima (Sort) | ~33 | ~10,000 | ~20,000,000 | Merge Sort / Quick Sort |
| **O(n²)** | Cuadrática | Pobre | 100 | 1,000,000 | 1,000,000,000,000 | Bubble Sort / Bucles anidados |
| **O(2ⁿ)** | Exponencial | Horrible | 1,024 | Incalculable | Incalculable | Fuerza bruta en RSA |

### 2. Clasificación Técnica de la Biblioteca

En esta biblioteca, hemos implementado algoritmos que cubren todo el espectro de rendimiento:

#### 🟢 Alta Eficiencia (Los "Motores" de la Web)
- **Búsqueda Binaria [O(log n)]**: La base de los índices de bases de datos.
- **Merge Sort / Quick Sort [O(n log n)]**: Algoritmos que permiten ordenar Big Data.
- **Dijkstra con Priority Queue [O(E log V)]**: Lo que permite que Google Maps calcule rutas en milisegundos.

#### 🟡 Eficiencia Moderada (Procesamiento Especializado)
- **DFS / BFS [O(V + E)]**: Eficientes para recorrer grafos, pero dependientes del número de conexiones.
- **Bellman-Ford [O(VE)]**: Más lento que Dijkstra, pero necesario para manejar pesos negativos.
- **K-Means [O(n * k * i)]**: Su tiempo crece con el número de datos ($n$), de grupos ($k$) y de iteraciones ($i$).

#### 🔴 Carga Computacional Pesada (Problemas Complejos)
- **Floyd-Warshall [O(n³)]**: Calcula todas las rutas posibles. Solo viable para redes pequeñas/medianas.
- **Algoritmos Genéticos**: Su rendimiento es variable y depende del tamaño de la población y el número de generaciones.
- **Simplex**: En el peor de los casos es exponencial, aunque en la práctica es muy eficiente para optimización industrial.

## 🏆 El Salón de la Fama de Big O

Es importante entender que **no existen "algoritmos de Big O"** como una categoría aislada. En realidad, **cada algoritmo que existe tiene un Big O**. Big O es la "regla" con la que medimos la velocidad de la "receta".

Aquí están los algoritmos más famosos del mundo clasificados por su "nota" de Big O:

### 🚀 Los Imbatibles: O(1) y O(log n)
- **Acceso a Arreglos [O(1)]**: Ir directo a una posición de memoria. Es el más rápido posible.
- **Búsqueda Binaria [O(log n)]**: La estrategia de "adivinar un número" dividiendo siempre a la mitad.
- **Operaciones de Stack/Queue [O(1)]**: Meter o sacar un elemento (Push/Pop).

### 🏃 Los Eficientes: O(n) y O(n log n)
- **Búsqueda Lineal [O(n)]**: Revisar uno por uno. Es el estándar para datos no estructurados.
- **Merge Sort / Quick Sort [O(n log n)]**: El límite de eficiencia para ordenar datos mediante comparaciones.
- **Heapsort [O(n log n)]**: Similar a Quick Sort pero con garantía de memoria constante.

### 🐢 Los Lentos: O(n²) y superiores
- **Bubble Sort [O(n²)]**: El ejemplo clásico de ineficiencia por bucles anidados.
- **Multiplicación de Matrices [O(n³)]**: La forma básica de multiplicar matrices (aunque existen métodos modernos como Strassen que bajan a $O(n^{2.8})$).
- **Viajante de Comercio (Brute Force) [O(n!)]**: Intentar probar todas las rutas posibles. Con solo 20 ciudades, tomaría miles de años.

---

## 💡 ¿Cómo identificar el Big O en tu código?

Puedes estimar el Big O de cualquier función mirando su estructura:
1. **Un solo bucle `for i in range(n)`** -> Suele ser **O(n)**.
2. **Dos bucles anidados `for i... for j...`** -> Suele ser **O(n²)**.
3. **Dividir los datos a la mitad en cada paso** -> Suele ser **O(log n)**.
4. **No hay bucles, solo cálculos directos** -> Suele ser **O(1)**.

### 2. Memoria vs. Tiempo (Trade-offs)
En la ingeniería de motores, a menudo sacrificamos memoria para ganar velocidad:
- **Merge Sort** es más predecible que **Quick Sort**, pero usa mucha más memoria (O(n)).
- **Filtros de Bloom** ahorran gigabytes de RAM a cambio de un pequeño error probabilístico (falsos positivos).
- **Programación Dinámica** (usada en Floyd-Warshall) almacena resultados previos para evitar recalcular, ganando velocidad a costa de espacio.

### 3. Criterios de Selección de Algoritmos
Para elegir el algoritmo correcto en un **Engine**, considera:
1. **Volumen de datos:** Si $n$ es pequeño, la simplicidad de un `Insertion Sort` puede ser mejor que la sobrecarga de un `Merge Sort`.
2. **Estado de los datos:** Si la lista está "casi ordenada", `Insertion Sort` es O(n), superando a todos los demás.
3. **Hardware:** En sistemas embebidos con poca RAM, preferimos algoritmos "In-place" (O(1) espacial) como `Heap Sort`.

---

## 🛠️ Cómo Usar
 Cada archivo `.py` es independiente. Para probar uno, simplemente ejecuta:
```bash
python3 nombre_carpeta/nombre_archivo.py
```
Ejemplo: `python3 busqueda/a_star.py`
