import time
import random
from busqueda import busqueda_lineal, busqueda_binaria_iterativa, busqueda_binaria_recursiva
from ordenamiento import ordenamiento_burbuja, ordenamiento_mezcla, ordenamiento_rapido

# Arreglo para pruebas de búsqueda
arr = [random.randint(1,100) for _ in range(10)]
elemento = arr[5]


print("Arreglo original:", arr)

# Pruebas de búsqueda

# Búsqueda Lineal
inicio = time.perf_counter()
resultado_lineal = busqueda_lineal(arr, elemento)
fin = time.perf_counter()

print(f"Tiempo búsqueda lineal: {fin - inicio} segundos, Resultado: {resultado_lineal}")


# Preparar arreglo ordenado para búsquedas binarias
arr_ordenado = sorted(arr)

# Búsqueda binaria iterativa
inicio = time.perf_counter()
resultado_binario_iterativa = busqueda_binaria_iterativa(arr_ordenado, elemento)
fin = time.perf_counter()
print(f"Tiempo búsqueda binaria iterativa: {fin - inicio} segundos, Resultado: {resultado_binario_iterativa}")


# Búsqueda binaria recursiva
inicio = time.perf_counter()
resultado_binaria_recursiva = busqueda_binaria_recursiva(arr_ordenado, elemento)
fin = time.perf_counter()

print(f"Tiempo búsqueda binaria recursiva: {fin - inicio} segundos, Resultado: {resultado_binaria_recursiva}")


# Pruebas de ordenamiento

# Arreglo para pruebas de ordenamiento
arr1 = [random.randint(1,100) for _ in range(10)]
arr2 = arr1.copy()
arr3 = arr1.copy()

# Ordenamiento Burbuja
inicio = time.perf_counter()
resultado_ordenamiento_burbuja = ordenamiento_burbuja(arr1)
fin = time.perf_counter()

print(f"Tiempo de ordenamiento burbuja: {fin - inicio} segundos, Resultado: {resultado_ordenamiento_burbuja}")


# Ordenamiento mezcla

inicio = time.perf_counter()
resultado_ordenamiento_mezcla = ordenamiento_mezcla(arr2)
fin = time.perf_counter()
print(f"Tiempo de ordenamiento de mezcla: {fin - inicio} segundos, Resultado: {resultado_ordenamiento_mezcla}")


# Ordenamiento rápido
inicio = time.perf_counter()
resultado_ordenamiento_rapido = ordenamiento_rapido(arr3)
fin = time.perf_counter()

print(f"Tiempo de ordenamiento rápido: {fin - inicio} segundos, Resultado: {resultado_ordenamiento_rapido}")