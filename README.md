# Catalogo Documental Administrativo - Proyecto DevOps (Semana 6)

Proyecto web local compuesto por una interfaz web en Nginx (`frontend`) y una API en Python Flask (`api`), orquestados con Docker Compose y validados mediante GitHub Actions.

## Requisitos previos
- Git instalado en el equipo local.
- Docker Desktop con Docker Compose habilitado.
- Navegador web.

## Estructura del proyecto
- `frontend/src/index.html`: interfaz web del catalogo.
- `frontend/Dockerfile`: construccion de la imagen Nginx.
- `api/src/app.py`: API Flask con los endpoints `/api/documentos` y `/health`.
- `api/src/requirements.txt`: dependencias de Python (`flask` y `pytest`).
- `api/tests/test_app.py`: pruebas unitarias basicas.
- `api/Dockerfile`: construccion de la imagen Python.
- `config/nginx.conf`: proxy inverso hacia `http://api:5000`.
- `compose.yaml`: definicion de servicios, red interna y volumen.
- `.env.example`: plantilla de variables de entorno sin valores reales.
- `.gitignore`: exclusion de `.env` y temporales de Python.
- `.github/workflows/ci-pipeline.yml`: flujo de integracion continua.

## Pasos de ejecucion local
1. Clonar el repositorio y entrar a la carpeta del proyecto.
2. Copiar el archivo de variables de entorno:
   ```bash
   cp .env.example .env
   ```
3. Validar la configuracion de Docker Compose:
   ```bash
   docker compose config
   ```
4. Construir e iniciar los contenedores:
   ```bash
   docker compose up -d --build
   ```
5. Verificar el estado y healthchecks:
   ```bash
   docker compose ps
   ```
6. Abrir en el navegador `http://localhost:8080`.
7. Revisar los logs de los servicios:
   ```bash
   docker compose logs
   ```
8. Detener el entorno de forma ordenada:
   ```bash
   docker compose down
   ```

## Pruebas unitarias locales
```bash
pip install -r api/src/requirements.txt
pytest
```
