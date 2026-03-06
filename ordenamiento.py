import random

def ordenamiento_burbuja(arr: list) -> list:
    """
    Descripción:
    Ordena una lista utilizando el algoritmo de burbuja.
    Compara elementos adyacentes y los intercambia si están en el orden incorrecto,
    repitiendo el proceso hasta que la lista esté ordenada.

    Parámetros:
    arr (list): Lista de números a ordenar.

    Retorna:
    list: Lista ordenada de menor a mayor.

    Ejemplo de uso:
    >>> ordenamiento_burbuja([5, 3, 8, 1])
    [1, 3, 5, 8]
    """
    n = len(arr)
    for i in range(n):
        for j in range(n - 1 - i):
            if arr[j] > arr[j+1]:
                # print("Intercambio:", arr)
                # Intercambio de elementos
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr
    

def ordenamiento_mezcla(arr: list) -> list:
    """
    Descripción:
    Ordena una lista utilizando el algoritmo de mezcla (merge sort).
    Divide la lista en mitades recursivamente, ordena cada mitad y
    luego las combina en orden.

    Parámetros:
    arr (list): Lista de números a ordenar.

    Retorna:
    list: Lista ordenada de menor a mayor.

    Ejemplo de uso:
    >>> ordenamiento_mezcla([10, 2, 7, 4])
    [2, 4, 7, 10]
    """
    # print(arr)
    if len(arr) > 1:
        mitad = len(arr) // 2
        arr_izq = arr[:mitad]
        arr_derecha = arr[mitad:]

        # Ordenar recursivamente las mitades
        ordenamiento_mezcla(arr_izq)
        ordenamiento_mezcla(arr_derecha)

        i = j = k = 0

        # Mezclar las dos mitades en orden
        while i < len(arr_izq) and  j < len(arr_derecha):
            if arr_izq[i] < arr_derecha[j]:
                arr[k] = arr_izq[i]
                i += 1
            else:
                arr[k] = arr_derecha[j]
                j += 1
            k += 1

        # Copiar elementos restantes
        while i < len(arr_izq):
            arr[k] = arr_izq[i]
            i += 1
            k += 1

        while j < len(arr_derecha):
            arr[k] = arr_derecha[j]
            j += 1
            k += 1

    return arr


def ordenamiento_rapido(arr: list) -> list:
    """
    Descripción:
    Ordena una lista utilizando el algoritmo rápido (quick sort).
    Selecciona un pivote, divide la lista en elementos menores, iguales y mayores,
    y aplica recursivamente el mismo proceso a las sublistas.

    Parámetros:
    arr (list): Lista de números a ordenar.

    Retorna:
    list: Lista ordenada de menor a mayor.

    Ejemplo de uso:
    >>> ordenamiento_rapido([9, 1, 6, 3])
    [1, 3, 6, 9]
    """
    if len(arr) <= 1:
        return arr
    pivote = arr[len(arr) // 2]

    arr_izq = [x for x in arr if x < pivote ]
    arr_derecho = [x for x in arr if x > pivote]
    arr_mitad = [ x for x in arr if x == pivote]

    return ordenamiento_rapido(arr_izq) + arr_mitad + ordenamiento_rapido(arr_derecho)
