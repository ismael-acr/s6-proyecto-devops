import os
from flask import Flask, jsonify, request

app = Flask(__name__)

# Variables de entorno cargadas desde .env (con valores por defecto para pruebas)
APP_ENV = os.getenv("APP_ENV", "local")
UNIDAD_ADMIN = os.getenv("UNIDAD_ADMIN", "Unidad Administrativa")
API_PORT = int(os.getenv("API_PORT", "5000"))

# Catalogo simulado de documentos internos
DOCUMENTOS = [
    {"id": "DOC-001", "titulo": "Manual de Compras Menores", "categoria": "Normativa", "version": "v2.4", "fecha_actualizacion": "2026-08-14", "estado": "Vigente"},
    {"id": "DOC-002", "titulo": "Instructivo de Viaticos", "categoria": "Finanzas", "version": "v1.8", "fecha_actualizacion": "2026-09-02", "estado": "Vigente"},
    {"id": "DOC-003", "titulo": "Protocolo de Respaldo TI", "categoria": "TI y Seguridad", "version": "v3.1", "fecha_actualizacion": "2026-10-11", "estado": "Vigente"},
    {"id": "DOC-004", "titulo": "Solicitud de Permisos", "categoria": "Recursos Humanos", "version": "v2.0", "fecha_actualizacion": "2026-07-20", "estado": "Vigente"},
    {"id": "DOC-005", "titulo": "Guia de Induccion", "categoria": "Recursos Humanos", "version": "v1.3", "fecha_actualizacion": "2026-11-05", "estado": "En revision"},
    {"id": "DOC-006", "titulo": "Politica de Versionado", "categoria": "Normativa", "version": "v1.0", "fecha_actualizacion": "2026-11-28", "estado": "Vigente"}
]


@app.route("/health")
def health():
    # Responde estado operativo para Docker Compose y pruebas
    return jsonify({"status": "ok", "service": "api", "environment": APP_ENV}), 200


@app.route("/api/documentos")
def obtener_documentos():
    # Filtra por categoria si viene el parametro en la URL
    categoria = request.args.get("categoria", "")
    if categoria and categoria != "Todas":
        resultado = [d for d in DOCUMENTOS if d["categoria"] == categoria]
    else:
        resultado = DOCUMENTOS

    categorias = sorted(list({d["categoria"] for d in DOCUMENTOS}))
    return jsonify({
        "unidad": UNIDAD_ADMIN,
        "total": len(resultado),
        "categorias": categorias,
        "documentos": resultado
    }), 200


if __name__ == "__main__":
    # Escucha en 0.0.0.0 para responder dentro de la red de Docker
    app.run(host="0.0.0.0", port=API_PORT)
