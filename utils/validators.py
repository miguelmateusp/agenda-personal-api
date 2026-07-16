import re

from utils.errors import ErrorDeValidacion

EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
TELEFONO_REGEX = re.compile(r"^[0-9+()\-\s]{7,20}$")


def _es_texto_no_vacio(valor):
    return isinstance(valor, str) and valor.strip() != ""


def validar_payload_contacto(payload, parcial=False):
    """
    Valida el cuerpo de la petición para crear/actualizar un contacto.

    payload esperado:
    {
        "nombre_completo": str,
        "numero_documento": str,
        "direccion": str (opcional),
        "correos": [str, ...],       # al menos 1
        "telefonos": [str, ...]      # al menos 1
    }

    Si `parcial=True` (usado en PUT/PATCH), solo valida los campos presentes.
    """
    errores = []

    if not isinstance(payload, dict):
        raise ErrorDeValidacion("El cuerpo de la petición debe ser un objeto JSON")

    campos_presentes = payload.keys()

    if not parcial or "nombre_completo" in campos_presentes:
        if not _es_texto_no_vacio(payload.get("nombre_completo")):
            errores.append("'nombre_completo' es obligatorio y debe ser texto no vacío")

    if not parcial or "numero_documento" in campos_presentes:
        if not _es_texto_no_vacio(payload.get("numero_documento")):
            errores.append("'numero_documento' es obligatorio y debe ser texto no vacío")

    direccion = payload.get("direccion")
    if direccion is not None and not isinstance(direccion, str):
        errores.append("'direccion' debe ser texto")

    if not parcial or "correos" in campos_presentes:
        correos = payload.get("correos")
        if not isinstance(correos, list) or len(correos) == 0:
            errores.append("'correos' debe ser una lista con al menos un correo electrónico")
        else:
            for correo in correos:
                if not isinstance(correo, str) or not EMAIL_REGEX.match(correo):
                    errores.append(f"El correo '{correo}' no tiene un formato válido")

    if not parcial or "telefonos" in campos_presentes:
        telefonos = payload.get("telefonos")
        if not isinstance(telefonos, list) or len(telefonos) == 0:
            errores.append("'telefonos' debe ser una lista con al menos un número telefónico")
        else:
            for telefono in telefonos:
                if not isinstance(telefono, str) or not TELEFONO_REGEX.match(telefono):
                    errores.append(f"El teléfono '{telefono}' no tiene un formato válido")

    if errores:
        raise ErrorDeValidacion("Datos de contacto inválidos", errores)
