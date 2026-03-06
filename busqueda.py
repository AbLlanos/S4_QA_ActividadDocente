
def busqueda_lineal(arr: list,elemento) -> int :

    """
    Descripción:
    Realiza una búsqueda lineal (secuencial) de un elemento en un arreglo.
    Recorre el arreglo desde el inicio hasta el final comparando cada elemento
    con el valor buscado.

    Parámetros:
    arr (list): Lista de elementos donde se realizará la búsqueda.
    elemento: Valor que se desea buscar en la lista.

    Retorna:
    int: Índice del elemento encontrado en la lista. Si no se encuentra, retorna -1.

    Ejemplo de uso:
    >>> busqueda_lineal([5, 10, 20], 10)
    1
    """

    for i in range(len(arr)):
        if arr[i] == elemento:
            return i
    return -1


def busqueda_binaria_iterativa(arr: list,elemento) -> int:

    """
    Descripción:
    Realiza una búsqueda binaria iterativa en un arreglo ordenado.
    Divide repetidamente el rango de búsqueda a la mitad comparando el
    elemento medio con el valor buscado, hasta encontrarlo o determinar
    que no existe.

    Parámetros:
    arr (list): Lista ordenada donde se realizará la búsqueda.
    elemento: Valor que se desea buscar en la lista.

    Retorna:
    int: Índice del elemento encontrado en la lista. Si no se encuentra, retorna -1.

    Ejemplo de uso:
    >>> busqueda_binaria_iterativa([5, 10, 20, 30], 20)
    2
    """

    izq = 0
    der = len(arr) - 1
    while izq <= der:
        medio = (izq + der) // 2
        if arr[medio] == elemento:
            return medio
        elif arr[medio] < elemento:
            izq = medio + 1
        else:
            der = medio - 1
  
    return -1


def busqueda_binaria_recursiva(arr: list, elemento, izq=0, der=None) -> int:

    """
    Descripción:
    Realiza una búsqueda binaria recursiva en un arreglo ordenado.
    Divide el arreglo en mitades y llama a sí misma sobre la mitad
    que puede contener el elemento, hasta encontrarlo o determinar
    que no está en la lista.

    Parámetros:
    arr (list): Lista ordenada donde se realizará la búsqueda.
    elemento: Valor que se desea buscar en la lista.
    izq (int): Índice inicial del rango de búsqueda (por defecto 0).
    der (int): Índice final del rango de búsqueda (por defecto len(arr)-1).

    Retorna:
    int: Índice del elemento encontrado en la lista. Si no se encuentra, retorna -1.

    Ejemplo de uso:
    >>> busqueda_binaria_recursiva([5, 10, 20, 30], 20)
    2
    """

    if not der: der = len(arr) - 1

    if izq > der: return -1

    medio = (izq + der) // 2

    if arr[medio] == elemento:
        return medio
    elif arr[medio] < elemento:
        return busqueda_binaria_recursiva(arr, elemento, medio + 1, der)
    else: 
        return busqueda_binaria_recursiva(arr, elemento, izq,  medio - 1,)