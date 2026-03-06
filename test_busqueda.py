import pytest
from busqueda import busqueda_lineal, busqueda_binaria_iterativa, busqueda_binaria_recursiva


arr = [5,10,20,30,40,50]


def test_busqueda_lineal():
    assert busqueda_lineal(arr,20) == 2
    assert busqueda_lineal(arr,5) == 0
    assert busqueda_lineal(arr,100) == -1


def test_busqueda_binaria_iterativa():
    assert busqueda_binaria_iterativa(arr,30) == 3
    assert busqueda_binaria_iterativa(arr,5) == 0
    assert busqueda_binaria_iterativa(arr,200) == -1


def test_busqueda_binaria_recursiva():
    assert busqueda_binaria_recursiva(arr,40) == 4
    assert busqueda_binaria_recursiva(arr,10) == 1
    assert busqueda_binaria_recursiva(arr,999) == -1