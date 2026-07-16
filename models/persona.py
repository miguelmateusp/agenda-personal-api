from database.connection import get_db


class PersonaModel:
    """Acceso a datos de la tabla `personas`."""

    @staticmethod
    def crear(nombre_completo, numero_documento, direccion):
        db = get_db()
        cursor = db.execute(
            """
            INSERT INTO personas (nombre_completo, numero_documento, direccion)
            VALUES (?, ?, ?)
            """,
            (nombre_completo, numero_documento, direccion),
        )
        db.commit()
        return cursor.lastrowid

    @staticmethod
    def obtener_por_id(persona_id):
        db = get_db()
        row = db.execute(
            "SELECT * FROM personas WHERE id = ?", (persona_id,)
        ).fetchone()
        return dict(row) if row else None

    @staticmethod
    def obtener_por_documento(numero_documento, excluir_id=None):
        db = get_db()
        if excluir_id is None:
            row = db.execute(
                "SELECT * FROM personas WHERE numero_documento = ?",
                (numero_documento,),
            ).fetchone()
        else:
            row = db.execute(
                "SELECT * FROM personas WHERE numero_documento = ? AND id != ?",
                (numero_documento, excluir_id),
            ).fetchone()
        return dict(row) if row else None

    @staticmethod
    def listar_todas():
        db = get_db()
        rows = db.execute("SELECT * FROM personas ORDER BY id").fetchall()
        return [dict(row) for row in rows]

    @staticmethod
    def actualizar(persona_id, nombre_completo, numero_documento, direccion):
        db = get_db()
        db.execute(
            """
            UPDATE personas
               SET nombre_completo = ?,
                   numero_documento = ?,
                   direccion = ?,
                   updated_at = CURRENT_TIMESTAMP
             WHERE id = ?
            """,
            (nombre_completo, numero_documento, direccion, persona_id),
        )
        db.commit()

    @staticmethod
    def eliminar(persona_id):
        db = get_db()
        db.execute("DELETE FROM personas WHERE id = ?", (persona_id,))
        db.commit()
