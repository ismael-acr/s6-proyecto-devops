import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))
from app import app


def test_health():
    # Verifica que /health responda 200 y status ok
    cliente = app.test_client()
    respuesta = cliente.get("/health")
    assert respuesta.status_code == 200
    assert respuesta.get_json()["status"] == "ok"


def test_documentos():
    # Verifica que /api/documentos devuelva los documentos simulados
    cliente = app.test_client()
    respuesta = cliente.get("/api/documentos")
    assert respuesta.status_code == 200
    datos = respuesta.get_json()
    assert datos["total"] == 99


def test_documentos_categoria():
    # Verifica el filtro por categoria Normativa
    cliente = app.test_client()
    respuesta = cliente.get("/api/documentos?categoria=Normativa")
    assert respuesta.status_code == 200
    datos = respuesta.get_json()
    assert datos["total"] == 2
