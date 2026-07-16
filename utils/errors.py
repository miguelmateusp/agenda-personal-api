class ErrorDeValidacion(Exception):
    """Se lanza cuando los datos de entrada no cumplen las reglas de negocio."""

    def __init__(self, mensaje, errores=None):
        super().__init__(mensaje)
        self.mensaje = mensaje
        self.errores = errores or []


class ContactoNoEncontrado(Exception):
    """Se lanza cuando no existe un contacto con el id solicitado."""

    def __init__(self, persona_id):
        super().__init__(f"No existe un contacto con id={persona_id}")
        self.persona_id = persona_id


class DocumentoDuplicado(Exception):
    """Se lanza cuando el número de documento ya está registrado."""

    def __init__(self, numero_documento):
        super().__init__(
            f"Ya existe un contacto registrado con el documento '{numero_documento}'"
        )
        self.numero_documento = numero_documento
