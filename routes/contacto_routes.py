from flask import Blueprint, request

from services.contacto_service import ContactoService
from utils.errors import ContactoNoEncontrado, DocumentoDuplicado, ErrorDeValidacion
from utils.responses import error, ok

contacto_bp = Blueprint("contactos", __name__, url_prefix="/api/contactos")


@contacto_bp.post("")
def crear_contacto():
    payload = request.get_json(silent=True) or {}
    try:
        contacto = ContactoService.crear_contacto(payload)
        return ok(contacto, status=201, mensaje="Contacto creado correctamente")
    except ErrorDeValidacion as e:
        return error(e.mensaje, status=422, errores=e.errores)
    except DocumentoDuplicado as e:
        return error(str(e), status=409)


@contacto_bp.get("")
def listar_contactos():
    contactos = ContactoService.listar_contactos()
    return ok(contactos, mensaje=f"{len(contactos)} contacto(s) encontrado(s)")


@contacto_bp.get("/<int:persona_id>")
def obtener_contacto(persona_id):
    try:
        contacto = ContactoService.obtener_contacto(persona_id)
        return ok(contacto)
    except ContactoNoEncontrado as e:
        return error(str(e), status=404)


@contacto_bp.put("/<int:persona_id>")
def actualizar_contacto(persona_id):
    payload = request.get_json(silent=True) or {}
    try:
        contacto = ContactoService.actualizar_contacto(persona_id, payload)
        return ok(contacto, mensaje="Contacto actualizado correctamente")
    except ContactoNoEncontrado as e:
        return error(str(e), status=404)
    except ErrorDeValidacion as e:
        return error(e.mensaje, status=422, errores=e.errores)
    except DocumentoDuplicado as e:
        return error(str(e), status=409)


@contacto_bp.delete("/<int:persona_id>")
def eliminar_contacto(persona_id):
    try:
        ContactoService.eliminar_contacto(persona_id)
        return ok(mensaje="Contacto eliminado correctamente")
    except ContactoNoEncontrado as e:
        return error(str(e), status=404)
