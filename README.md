Análisis Comparativo: Graham Scan vs QuickHull (Convex Hull 2D)

Programa desarrollado en Python para evaluar y comparar el tiempo de ejecución de Graham Scan y QuickHull al calcular la envolvente convexa (Convex Hull) de un conjunto finito de puntos en el plano bidimensional.

Condiciones y restricciones del experimento
• Entrada manual: El usuario ingresa por consola la cantidad total de puntos (\(n\)) a generar en cada prueba.
• Reproducibilidad: Se fija una semilla aleatoria (random.seed(42)) para que ambos algoritmos procesen exactamente el mismo conjunto de coordenadas en cada ejecución.
• Medición de precisión: Se emplea time.perf_counter() para cronometrar únicamente el cálculo del cierre convexo, excluyendo el tiempo de generación de puntos.
• Implementación nativa: Desarrollado utilizando únicamente librerías estándar de Python (math, random, time), sin dependencias externas.

Algoritmos evaluados
• Graham Scan: Construye el polígono convexo de forma incremental. Localiza el punto inferior izquierdo (\(p_{\min }\)), ordena los demás puntos según su ángulo polar mediante Timsort (sorted()) y descarta giros a la derecha usando una pila. Mantiene una complejidad temporal estable de \(O(n \log n)\) en el mejor, promedio y peor caso.
• QuickHull: Aplica la estrategia de divide y vencerás (similar a Quicksort). Ubica los extremos horizontales y particiona el plano recursivamente buscando el punto más lejano a cada segmento frontera para descartar los puntos internos. Tiene una complejidad promedio de \(O(n \log n)\) (hasta \(O(n)\) lineal en casos favorables), pero degenera a \(O(n^2)\) cuando casi todos los puntos forman parte del contorno.

Escenarios de prueba
• Escenario A (Puntos uniformes dentro de un círculo, \(h \ll n\)): Genera \(n\) puntos distribuidos uniformemente dentro del área de un círculo de radio \(1000\) (\(r = 1000\sqrt{u}\), \(\theta \in [0, 2\pi]\)), donde solo una fracción reducida pertenece al cierre convexo.
• Escenario B (Puntos sobre una circunferencia, \(h \approx n\)): Ubica los \(n\) puntos estrictamente sobre el borde de una circunferencia (\(\theta = \frac{i \cdot 2\pi}{n}\)). Al no existir tres puntos colineales, prácticamente todos los puntos forman vértices del contorno.
• Escenario C (Dataset masivo con hull fijo en \(h = 4\)): Coloca 4 puntos fijos en las esquinas de un cuadrado de \(10,000\) unidades de lado y agrupa los \(n - 4\) puntos restantes en un área central de \(2 \times 2\), aislando el crecimiento de \(n\) con un cierre convexo constante (requiere \(n \ge 4\)).

Estructuras de datos y lógica utilizada

Estructuras lineales
• Listas y tuplas: Almacenan de forma secuencial las coordenadas \((x, y)\) de cada conjunto de puntos y las particiones generadas en cada etapa.
• Pilas (stack): Implementadas sobre listas en Graham Scan (operaciones LIFO con append() y pop()) para construir incrementalmente la frontera convexa descartando vértices que generan giros a la derecha.

Estructuras no lineales
• Conjuntos (set): Utilizados al inicio de QuickHull (basados internamente en tablas hash) para eliminar puntos duplicados en tiempo promedio \(O(1)\) y evitar cálculos redundantes.
• Árboles implícitos (recursividad y Timsort): Representados mediante la pila de llamadas recursivas en _quickhull_lado() para particionar jerárquicamente el espacio en subregiones, así como en la estructura de árbol binario empleada internamente por el algoritmo de ordenamiento Timsort (sorted()).

Lógica geométrica y matemática
• Producto cruzado (orientacion()): Evalúa en tiempo constante \(O(1)\) el sentido de giro entre tres puntos consecutivos y su distancia relativa.
• Cálculo polar y trigonométrico: Uso de math.atan2() para ordenar ángulos respecto a \(p_{\min }\) y funciones trigonométricas para distribuir los puntos en cada escenario.

Ejecución

El programa puede ejecutarse desde cualquier IDE (VS Code, PyCharm, IDLE, Spyder) o desde la terminal con Python 3:

1. Clona el repositorio:bash
git clone https://github.com/pdupontgongora-ghb/analisis-graham-scan-quickhull.git

2. Entra a la carpeta y ejecuta el archivo:bash
cd analisis-graham-scan-quickhull
python "Calculo Convex Hull.py"
