import pytest
from busqueda import busqueda_lineal, busqueda_binaria_interativa, busqueda_binaria_rcursiva

# ------------------------
# 🔹 BUSQUEDA LINEAL
# ------------------------

def test_busqueda_lineal_encontrado():
    arr = [4, 5, 3, 8, 9]
    assert busqueda_lineal(arr, 9) == 4   # valor 9 está en índice 4

def test_busqueda_lineal_en_lista_con_repetidos():
    arr = [1, 2, 2, 3, 4]
    assert busqueda_lineal(arr, 2) == 1   # devuelve el primer índice del 2

def test_busqueda_lineal_no_encontrado():
    arr = [10, 20, 30, 40, 50]
    assert busqueda_lineal(arr, 99) is None   # valor no encontrado

# ------------------------
# 🔹 BUSQUEDA BINARIA ITERATIVA
# ------------------------

def test_busqueda_binaria_iterativa_encontrado():
    arr = [1, 3, 5, 7, 9, 11]
    assert busqueda_binaria_interativa(arr, 7) == 3

def test_busqueda_binaria_iterativa_valor_menor():
    arr = [10, 20, 30, 40, 50]
    assert busqueda_binaria_interativa(arr, 10) == 0   # primer valor

def test_busqueda_binaria_iterativa_no_encontrado():
    arr = [1, 2, 3, 4, 5, 6]
    assert busqueda_binaria_interativa(arr, 10) == -1

# ------------------------
# 🔹 BUSQUEDA BINARIA RECURSIVA
# ------------------------

def test_busqueda_binaria_recursiva_encontrado():
    arr = [2, 4, 6, 8, 10]
    assert busqueda_binaria_rcursiva(arr, 8) == 3

def test_busqueda_binaria_recursiva_valor_mayor():
    arr = [1, 3, 5, 7, 9]
    assert busqueda_binaria_rcursiva(arr, 9) == 4   # último valor

def test_busqueda_binaria_recursiva_no_encontrado():
    arr = [2, 4, 6, 8, 10]
    assert busqueda_binaria_rcursiva(arr, 7) == -1
