from ordenamiento import ordenamiento_burbuja, ordenamiento_mezcla, ordenamiento_rapido

# PRUEBAS DE ORDENAMIENTO BURBUJA

def test_burbuja_desordenada():
    arr = [5, 3, 8, 1]
    assert ordenamiento_burbuja(arr.copy()) == [1, 3, 5, 8]

def test_burbuja_ya_ordenada():
    arr = [1, 2, 3, 4]
    assert ordenamiento_burbuja(arr.copy()) == [1, 2, 3, 4]

def test_burbuja_repetidos():
    arr = [4, 2, 4, 1, 2]
    assert ordenamiento_burbuja(arr.copy()) == [1, 2, 2, 4, 4]


# PRUEBAS DE ORDENAMIENTO MEZCLA

def test_mezcla_desordenada():
    arr = [10, 2, 7, 4]
    assert ordenamiento_mezcla(arr.copy()) == [2, 4, 7, 10]

def test_mezcla_ya_ordenada():
    arr = [1, 2, 3, 4, 5]
    assert ordenamiento_mezcla(arr.copy()) == [1, 2, 3, 4, 5]

def test_mezcla_repetidos():
    arr = [3, 1, 2, 3, 1]
    assert ordenamiento_mezcla(arr.copy()) == [1, 1, 2, 3, 3]


# PRUEBAS DE ORDENAMIENTO RÁPIDO

def test_rapido_desordenada():
    arr = [9, 1, 6, 3]
    assert ordenamiento_rapido(arr.copy()) == [1, 3, 6, 9]

def test_rapido_ya_ordenada():
    arr = [2, 4, 6, 8]
    assert ordenamiento_rapido(arr.copy()) == [2, 4, 6, 8]

def test_rapido_repetidos():
    arr = [5, 2, 5, 3, 2]
    assert ordenamiento_rapido(arr.copy()) == [2, 2, 3, 5, 5]