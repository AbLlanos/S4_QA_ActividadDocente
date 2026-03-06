from ordenamiento import ordenamiento_burbuja, ordenamiento_mezcla, ordenamiento_rapido


def test_burbuja():
    arr = [5,3,8,1]
    assert ordenamiento_burbuja(arr.copy()) == [1,3,5,8]


def test_merge_sort():
    arr = [10,2,7,4]
    assert ordenamiento_mezcla(arr.copy()) == [2,4,7,10]


def test_quick_sort():
    arr = [9,1,6,3]
    assert ordenamiento_rapido(arr.copy()) == [1,3,6,9]