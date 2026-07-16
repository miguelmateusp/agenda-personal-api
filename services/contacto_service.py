from models.correo import CorreoModel
from models.persona import PersonaModel
from models.telefono import TelefonoModel
from utils.errors import ContactoNoEncontrado, DocumentoDuplicado, ErrorDeValidacion
from utils.validators import validar_payload_contacto


class ContactoService:
    """Orquesta las reglas de negocio de la agenda personal."""

    @staticmethod
    def _armar_contacto(persona):
        return {
            "id": persona["id"],
            "nombre_completo": persona["nombre_completo"],
            "numero_documento": persona["numero_documento"],
            "direccion": persona["direccion"],
            "correos": [c["correo_electronico"] for c in CorreoModel.listar_por_persona(persona["id"])],
            "telefonos": [t["numero_telefono"] for t in TelefonoModel.listar_por_persona(persona["id"])],
            "creado_en": persona["created_at"],
            "actualizado_en": persona["updated_at"],
        }

    @classmethod
    def crear_contacto(cls, payload):
        validar_payload_contacto(payload, parcial=False)

        numero_documento = payload["numero_documento"].strip()
        if PersonaModel.obtener_por_documento(numero_documento):
            raise DocumentoDuplicado(numero_documento)

        persona_id = PersonaModel.crear(
            nombre_completo=payload["nombre_completo"].strip(),
            numero_documento=numero_documento,
            direccion=(payload.get("direccion") or "").strip() or None,
        )
        CorreoModel.crear_varios(persona_id, payload["correos"])
        TelefonoModel.crear_varios(persona_id, payload["telefonos"])

        return cls.obtener_contacto(persona_id)

    @classmethod
    def listar_contactos(cls):
        personas = PersonaModel.listar_todas()
        return [cls._armar_contacto(p) for p in personas]

    @classmethod
    def obtener_contacto(cls, persona_id):
        persona = PersonaModel.obtener_por_id(persona_id)
        if persona is None:
            raise ContactoNoEncontrado(persona_id)
        return cls._armar_contacto(persona)

    @classmethod
    def actualizar_contacto(cls, persona_id, payload):
        persona = PersonaModel.obtener_por_id(persona_id)
        if persona is None:
            raise ContactoNoEncontrado(persona_id)

        validar_payload_contacto(payload, parcial=True)

        nombre_completo = payload.get("nombre_completo", persona["nombre_completo"]).strip()
        numero_documento = payload.get("numero_documento", persona["numero_documento"]).strip()
        direccion = payload.get("direccion", persona["direccion"])

        if numero_documento != persona["numero_documento"]:
            if PersonaModel.obtener_por_documento(numero_documento, excluir_id=persona_id):
                raise DocumentoDuplicado(numero_documento)

        PersonaModel.actualizar(persona_id, nombre_completo, numero_documento, direccion)

        if "correos" in payload:
            CorreoModel.reemplazar_todos(persona_id, payload["correos"])
        if "telefonos" in payload:
            TelefonoModel.reemplazar_todos(persona_id, payload["telefonos"])

        return cls.obtener_contacto(persona_id)

    @classmethod
    def eliminar_contacto(cls, persona_id):
        persona = PersonaModel.obtener_por_id(persona_id)
        if persona is None:
            raise ContactoNoEncontrado(persona_id)
        PersonaModel.eliminar(persona_id)
