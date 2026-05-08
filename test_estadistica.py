import pytest
from src.estadistica import calcular_promedio

def test_lista_vacia():
    assert calcular_promedio([]) is None

def test_un_solo_elemento():
    assert calcular_promedio([5]) == 5.0

def test_promedio_normal():
    assert calcular_promedio([1, 2, 3]) == 2.0

def test_valores_negativos():
    assert calcular_promedio([-2, -4]) == -3.0

def test_mezcla_positivos_negativos():
    assert calcular_promedio([-1, 1]) == 0.0

def test_muchos_valores():
    assert calcular_promedio([10, 20, 30, 40]) == 25.0

def test_no_retorna_valor_fijo():
    assert calcular_promedio([2, 4]) == 3.0
    assert calcular_promedio([10, 10]) == 10.0
