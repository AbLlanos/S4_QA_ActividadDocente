import pytest
from busqueda import busqueda_lineal, busqueda_binaria_iterativa, busqueda_binaria_recursiva

arr = [5, 10, 20, 30, 40, 50]

def test_busqueda_lineal():
    # Caso 1: elemento en el medio
    assert busqueda_lineal(arr, 20) == 2
    # Caso 2: elemento al principio
    assert busqueda_lineal(arr, 5) == 0
    # Caso 3: elemento no existe
    assert busqueda_lineal(arr, 100) == -1

def test_busqueda_binaria_iterativa():
    # Caso 1: elemento en el medio
    assert busqueda_binaria_iterativa(arr, 30) == 3
    # Caso 2: elemento al principio
    assert busqueda_binaria_iterativa(arr, 5) == 0
    # Caso 3: elemento no existe
    assert busqueda_binaria_iterativa(arr, 200) == -1

def test_busqueda_binaria_recursiva():
    # Caso 1: elemento en la mitad superior
    assert busqueda_binaria_recursiva(arr, 40) == 4
    # Caso 2: elemento en la mitad inferior
    assert busqueda_binaria_recursiva(arr, 10) == 1
    # Caso 3: elemento no existe
    assert busqueda_binaria_recursiva(arr, 999) == -1