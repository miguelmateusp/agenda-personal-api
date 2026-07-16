from database.connection import get_db


class TelefonoModel:
    """Acceso a datos de la tabla `telefonos`. Un contacto puede tener varios."""

    @staticmethod
    def crear_varios(persona_id, telefonos):
        db = get_db()
        db.executemany(
            "INSERT INTO telefonos (persona_id, numero_telefono) VALUES (?, ?)",
            [(persona_id, telefono) for telefono in telefonos],
        )
        db.commit()

    @staticmethod
    def listar_por_persona(persona_id):
        db = get_db()
        rows = db.execute(
            "SELECT id, numero_telefono FROM telefonos WHERE persona_id = ? ORDER BY id",
            (persona_id,),
        ).fetchall()
        return [dict(row) for row in rows]

    @staticmethod
    def eliminar_por_persona(persona_id):
        db = get_db()
        db.execute("DELETE FROM telefonos WHERE persona_id = ?", (persona_id,))
        db.commit()

    @staticmethod
    def reemplazar_todos(persona_id, telefonos):
        """Elimina los teléfonos existentes de la persona y registra los nuevos."""
        db = get_db()
        db.execute("DELETE FROM telefonos WHERE persona_id = ?", (persona_id,))
        db.executemany(
            "INSERT INTO telefonos (persona_id, numero_telefono) VALUES (?, ?)",
            [(persona_id, telefono) for telefono in telefonos],
        )
        db.commit()
