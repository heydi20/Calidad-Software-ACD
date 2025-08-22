import pytest
from ordenamiento import (
    ordenamiento_burbuja,
    ordenamiento_seleccion,
    ordenamiento_insercion,
    ordenamiento_mezcla,
    ordenamiento_rapido
)

# ------------------------
# 🔹 ORDENAMIENTO BURBUJA
# ------------------------
def test_burbuja_simple():
    arr = [5, 3, 8, 4, 2]
    resultado, _ = ordenamiento_burbuja(arr)
    assert resultado == [2, 3, 4, 5, 8]

def test_burbuja_negativos():
    arr = [-5, -1, -3, -2, 0]
    resultado, _ = ordenamiento_burbuja(arr)
    assert resultado == [-5, -3, -2, -1, 0]

def test_burbuja_valor_no_existe():
    arr = [8, 3, 5, 1]
    resultado, _ = ordenamiento_burbuja(arr)
    assert resultado == [1, 3, 5, 8]
    assert 99 not in resultado

# ------------------------
# 🔹 ORDENAMIENTO SELECCIÓN
# ------------------------
def test_seleccion_simple():
    arr = [9, 7, 6, 5, 2]
    resultado = ordenamiento_seleccion(arr)
    assert resultado == [2, 5, 6, 7, 9]

def test_seleccion_repetidos():
    arr = [4, 2, 2, 1, 3]
    resultado = ordenamiento_seleccion(arr)
    assert resultado == [1, 2, 2, 3, 4]

def test_seleccion_valor_no_existe():
    arr = [10, 5, 3, 8]
    resultado = ordenamiento_seleccion(arr)
    assert resultado == [3, 5, 8, 10]
    assert 44 not in resultado

# ------------------------
# 🔹 ORDENAMIENTO INSERCIÓN
# ------------------------
def test_insercion_simple():
    arr = [9, 7, 6, 5, 2]
    resultado = ordenamiento_insercion(arr)
    assert resultado == [2, 5, 6, 7, 9]

def test_insercion_negativos():
    arr = [-2, -5, -1, -3]
    resultado = ordenamiento_insercion(arr)
    assert resultado == [-5, -3, -2, -1]

def test_insercion_valor_no_existe():
    arr = [7, 2, 5, 1]
    resultado = ordenamiento_insercion(arr)
    assert resultado == [1, 2, 5, 7]
    assert 50 not in resultado

# ------------------------
# 🔹 ORDENAMIENTO MEZCLA
# ------------------------
def test_mezcla_simple():
    arr = [38, 27, 43, 3, 9, 82, 10]
    resultado, _ = ordenamiento_mezcla(arr)
    assert resultado == [3, 9, 10, 27, 38, 43, 82]

def test_mezcla_repetidos():
    arr = [4, 1, 3, 4, 2]
    resultado, _ = ordenamiento_mezcla(arr)
    assert resultado == [1, 2, 3, 4, 4]

def test_mezcla_valor_no_existe():
    arr = [15, 7, 9, 1]
    resultado, _ = ordenamiento_mezcla(arr)
    assert resultado == [1, 7, 9, 15]
    assert 20 not in resultado

# ------------------------
# 🔹 ORDENAMIENTO RÁPIDO
# ------------------------
def test_rapido_simple():
    arr = [9, 7, 6, 5, 2]
    resultado, _ = ordenamiento_rapido(arr)
    assert resultado == [2, 5, 6, 7, 9]

def test_rapido_repetidos():
    arr = [3, 6, 2, 3, 1]
    resultado, _ = ordenamiento_rapido(arr)
    assert resultado == [1, 2, 3, 3, 6]

def test_rapido_valor_no_existe():
    arr = [8, 4, 5, 1]
    resultado, _ = ordenamiento_rapido(arr)
    assert resultado == [1, 4, 5, 8]
    assert 14 not in resultado
