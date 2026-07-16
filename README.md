# Agenda Personal API

API REST hecha con Flask y SQLite para el punto 5 de la prueba técnica.

## Enunciado atendido

Resuelve el punto 5 de la prueba técnica: agenda de contactos con teléfonos y correos múltiples.

## Stack tecnológico

Python + Flask + SQLite.
No se usó un ORM a propósito, para mostrar manejo explícito de SQL y del
modelo relacional.

## Estructura del proyecto

agenda-personal-api/
├── app.py
├── config.py
├── database/       # conexión y schema
├── models/          # acceso a datos
├── services/         # lógica de negocio
├── routes/            # endpoints
├── utils/
└── tests/

Separé rutas, lógica y acceso a datos en carpetas distintas.

## Modelo de datos

3 tablas: personas, correos, telefonos. Relación 1 a N (una persona puede tener varios correos y teléfonos), conectadas por persona_id.

## Instalación

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 app.py

## Endpoints

- GET /api/contactos - lista todos
- POST /api/contactos - crea uno
- GET /api/contactos/<id> - trae uno específico
- PUT /api/contactos/<id> - actualiza
- DELETE /api/contactos/<id> - elimina
- GET /api/health - healthcheck

## Tests

python3 -m unittest discover -s tests -v

## Extras

Documentación interactiva (Swagger) en /api/docs con el servidor corriendo.

## Notas

- Punto 5 de la prueba técnica
- El puerto 5000 choca con AirPlay Receiver en Mac, por eso el server corre en 5001
- Swagger UI puede fallar con "TypeError: Load failed" si la página se abre en localhost pero el server responde en 127.0.0.1 (o viceversa), el navegador los trata como orígenes distintos. Por eso openapi.yaml tiene ambos como servers.