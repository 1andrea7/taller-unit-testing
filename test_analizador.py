import pytest
import requests
from unittest.mock import patch, Mock
from src.analizador import analizar_texto

def test_respuesta_exitosa():
    mock_resp = Mock()
    mock_resp.text = "hola mundo\nesta es otra linea\nuna mas"
    mock_resp.raise_for_status = Mock()

    with patch("src.analizador.requests.get", return_value=mock_resp):
        lineas, caracteres = analizar_texto("http://fake.com")
        assert lineas == 3
        assert caracteres > 0

def test_fallo_luego_exito():
    mock_resp = Mock()
    mock_resp.text = "hola\nmundo"
    mock_resp.raise_for_status = Mock()

    with patch("src.analizador.requests.get", side_effect=[
        requests.RequestException("fallo"),
        mock_resp
    ]):
        lineas, caracteres = analizar_texto("http://fake.com")
        assert lineas == 2

def test_fallo_total():
    with patch("src.analizador.requests.get",
               side_effect=requests.RequestException("fallo")):
        with pytest.raises(RuntimeError):
            analizar_texto("http://fake.com")
