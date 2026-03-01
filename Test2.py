import random
import time
import bisect

# Parámetros
NUM_COUNT = 10_000_000
RANGE_MIN = -50_000_000
RANGE_MAX = 50_000_000
FILE_NAME = "datos.txt"

# --------------------------------------------
#  Generar archivo
# --------------------------------------------
print("Generando archivo...")

with open(FILE_NAME, "w") as file:
    for _ in range(NUM_COUNT):
        file.write(str(random.randint(RANGE_MIN, RANGE_MAX)) + "\n")

print("Archivo generado.")

# --------------------------------------------
# Cargar datos y construir estructuras
# --------------------------------------------
print("Cargando datos...")

with open(FILE_NAME, "r") as file:
    datos = list(map(int, file))

print("Construyendo estructuras...")

# Estructura 1: Tabla Hash
estructura_hash = set(datos)

# Estructura 2: Arreglo Ordenado
estructura_ordenada = sorted(datos)

print("Estructuras listas.")

# --------------------------------------------
# Búsqueda manual
# --------------------------------------------
def buscar_hash(numero):
    return numero in estructura_hash

def buscar_binaria(numero):
    pos = bisect.bisect_left(estructura_ordenada, numero)
    if pos < len(estructura_ordenada) and estructura_ordenada[pos] == numero:
        return True
    return False

numero_usuario = int(input("Ingrese número a buscar: "))

print("\nResultado:")
print("Hash:", "Encontrado" if buscar_hash(numero_usuario) else "No encontrado")
print("Binaria:", "Encontrado" if buscar_binaria(numero_usuario) else "No encontrado")

# --------------------------------------------
# 1000 búsquedas automáticas y medición
# --------------------------------------------
BUSQUEDAS = 1000

print("\nEjecutando 1000 búsquedas automáticas...")

# Hash
inicio = time.time()
for _ in range(BUSQUEDAS):
    n = random.randint(RANGE_MIN, RANGE_MAX)
    buscar_hash(n)
fin = time.time()

tiempo_hash = (fin - inicio) / BUSQUEDAS

# Binaria
inicio = time.time()
for _ in range(BUSQUEDAS):
    n = random.randint(RANGE_MIN, RANGE_MAX)
    buscar_binaria(n)
fin = time.time()

tiempo_binaria = (fin - inicio) / BUSQUEDAS

# Resultados
print("\nTiempo promedio por búsqueda:")
print(f"Hash: {tiempo_hash:.10f} segundos")
print(f"Binaria: {tiempo_binaria:.10f} segundos")