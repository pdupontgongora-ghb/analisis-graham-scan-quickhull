"""
Comparacion de tiempo de ejecucion: Graham Scan vs QuickHull (2D)
-------------------------------------------------------------------
El usuario ingresa manualmente la cantidad de puntos y el programa
muestra el tiempo de ejecucion de ambos algoritmos para esa cantidad,
en tres escenarios distintos:

  Escenario A: puntos uniformes DENTRO de un circulo de radio 1000
               (h << n: pocos puntos forman parte del hull)

  Escenario B: puntos estrictamente SOBRE una circunferencia de radio 1000
               (h ~= n: practicamente todos los puntos forman el hull,
               ya que una circunferencia es estrictamente convexa y no
               tiene tres puntos alineados)

  Escenario C: dataset masivo con un hull fijo de exactamente 4 puntos
               (las 4 esquinas de un cuadrado extremo) y el resto de los
               puntos comprimidos en un area minuscula en el centro.
               Util para aislar el efecto de n, ya que h se mantiene
               constante en 4 sin importar que tan grande sea n.

NOTA sobre la variabilidad del tiempo:
Se fija una semilla aleatoria (random.seed) para que los puntos
generados sean siempre los mismos en cada ejecucion con el mismo n.
Aun asi, el tiempo medido puede variar levemente entre corridas,
debido al ruido propio del sistema operativo al medir tiempos muy
cortos (esto es normal y no se puede eliminar por completo).
"""

import math
import random
import time

random.seed(42)   # fija los puntos generados: mismos puntos en cada corrida

# ------------------------------------------------------------------
# 1. Algoritmo de graham Scan
# ------------------------------------------------------------------

def orientacion(p, q, r):
    """Producto cruzado (p,q) x (p,r). >0: giro izquierda, <0: giro derecha."""
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def graham_scan(P):
    """Algoritmo de Graham Scan. Complejidad O(n log n)."""
    start = None
    for i, (x, y) in enumerate(P):
        if start is None or y < start[1]:
            start = P[i]
        if start[1] == y and start[0] > x:
            start = P[i]
    pmin = start

    puntos_ordenados = sorted(
        [p for p in P if p != pmin],
        key=lambda p: (
            math.atan2(p[1] - pmin[1], p[0] - pmin[0]),
            (p[0] - pmin[0]) ** 2 + (p[1] - pmin[1]) ** 2,
        ),
    )

    stack = [pmin]
    for p in puntos_ordenados:
        while len(stack) > 1 and orientacion(stack[-2], stack[-1], p) <= 0:
            stack.pop()
        stack.append(p)
    return stack

# ------------------------------------------------------------------
# 2. Algoritmo de quick hull
# ------------------------------------------------------------------


def _quickhull_lado(puntos, p1, p2):
    """Encuentra recursivamente los puntos del hull al lado externo de p1-p2."""
    if not puntos:
        return []

    farthest = max(puntos, key=lambda p: abs(orientacion(p1, p2, p)))

    izquierda = [p for p in puntos if p != farthest and orientacion(p1, farthest, p) > 0]
    derecha = [p for p in puntos if p != farthest and orientacion(farthest, p2, p) > 0]

    return _quickhull_lado(izquierda, p1, farthest) + [farthest] + _quickhull_lado(derecha, farthest, p2)


def quickhull(P):
    """Algoritmo QuickHull. Complejidad promedio O(n log n), peor caso O(n^2)."""
    puntos = list(set(P))
    if len(puntos) < 3:
        return puntos

    puntos.sort()
    izq = puntos[0]
    der = puntos[-1]

    superior = [p for p in puntos[1:-1] if orientacion(izq, der, p) > 0]
    inferior = [p for p in puntos[1:-1] if orientacion(izq, der, p) < 0]

    hull = [izq]
    hull += _quickhull_lado(superior, izq, der)
    hull.append(der)
    hull += _quickhull_lado(inferior, der, izq)
    return hull


# ------------------------------------------------------------------
# 3. Generadores de puntos para cada escenario
# ------------------------------------------------------------------

def generar_escenario_A(n):
    """Puntos uniformes DENTRO de un circulo de radio 1000 (h << n)."""
    puntos = []
    for _ in range(n):
        r = 1000 * math.sqrt(random.random())
        theta = random.random() * 2 * math.pi
        puntos.append((r * math.cos(theta), r * math.sin(theta)))
    return puntos


def generar_escenario_B(n):
    """Puntos estrictamente SOBRE una circunferencia de radio 1000 (h ~= n)."""
    puntos = []
    for i in range(n):
        theta = (i * 2 * math.pi) / n
        puntos.append((1000 * math.cos(theta), 1000 * math.sin(theta)))
    return puntos


def generar_escenario_C(n):
    """Dataset masivo: hull fijo de 4 puntos + el resto comprimido en el centro."""
    puntos = [(-5000, -5000), (5000, -5000), (5000, 5000), (-5000, 5000)]
    for _ in range(n - 4):
        puntos.append((random.uniform(-1, 1), random.uniform(-1, 1)))
    return puntos


# ------------------------------------------------------------------
# 4. Prueba manual
# ------------------------------------------------------------------

n = int(input("Ingrese la cantidad de puntos a generar: "))

# --- Escenario A: puntos uniformes dentro del circulo ---
puntos_a = generar_escenario_A(n)

t0 = time.perf_counter()
graham_scan(puntos_a)

t1 = time.perf_counter()
tiempo_graham_a = t1 - t0

t0 = time.perf_counter()
quickhull(puntos_a)
t1 = time.perf_counter()
tiempo_quick_a = t1 - t0

print(f"\nEscenario A (puntos dentro del circulo, h << n), n = {n}")
print(f"  Graham Scan : {tiempo_graham_a:.5f} s")
print(f"  QuickHull   : {tiempo_quick_a:.5f} s")

# --- Escenario B: puntos sobre la circunferencia ---
puntos_b = generar_escenario_B(n)

t0 = time.perf_counter()
graham_scan(puntos_b)
t1 = time.perf_counter()
tiempo_graham_b = t1 - t0

t0 = time.perf_counter()
quickhull(puntos_b)
t1 = time.perf_counter()
tiempo_quick_b = t1 - t0

print(f"\nEscenario B (puntos sobre la circunferencia, h ~= n), n = {n}")
print(f"  Graham Scan : {tiempo_graham_b:.5f} s")
print(f"  QuickHull   : {tiempo_quick_b:.5f} s")

# --- Escenario C: dataset masivo con hull fijo en 4 puntos ---
if n < 4:
    print("\nEscenario C requiere n >= 4 (se necesitan al menos las 4 esquinas). Se omite.")
else:
    puntos_c = generar_escenario_C(n)
    t0 = time.perf_counter()
    graham_scan(puntos_c)
    t1 = time.perf_counter()
    tiempo_graham_c = t1 - t0

    t0 = time.perf_counter()
    quickhull(puntos_c)
    t1 = time.perf_counter()
    tiempo_quick_c = t1 - t0

    print(f"\nEscenario C (dataset masivo, hull fijo en 4 puntos), n = {n}")
    print(f"  Graham Scan : {tiempo_graham_c:.5f} s")
    print(f"  QuickHull   : {tiempo_quick_c:.5f} s")


