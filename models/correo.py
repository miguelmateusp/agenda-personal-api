from database.connection import get_db


class CorreoModel:
    """Acceso a datos de la tabla `correos`. Un contacto puede tener varios."""

    @staticmethod
    def crear_varios(persona_id, correos):
        db = get_db()
        db.executemany(
            "INSERT INTO correos (persona_id, correo_electronico) VALUES (?, ?)",
            [(persona_id, correo) for correo in correos],
        )
        db.commit()

    @staticmethod
    def listar_por_persona(persona_id):
        db = get_db()
        rows = db.execute(
            "SELECT id, correo_electronico FROM correos WHERE persona_id = ? ORDER BY id",
            (persona_id,),
        ).fetchall()
        return [dict(row) for row in rows]

    @staticmethod
    def eliminar_por_persona(persona_id):
        db = get_db()
        db.execute("DELETE FROM correos WHERE persona_id = ?", (persona_id,))
        db.commit()

    @staticmethod
    def reemplazar_todos(persona_id, correos):
        """Elimina los correos existentes de la persona y registra los nuevos."""
        db = get_db()
        db.execute("DELETE FROM correos WHERE persona_id = ?", (persona_id,))
        db.executemany(
            "INSERT INTO correos (persona_id, correo_electronico) VALUES (?, ?)",
            [(persona_id, correo) for correo in correos],
        )
        db.commit()
