import os

from flask import Flask

from config import config_by_name
from database.connection import init_db, register_db
from routes.contacto_routes import contacto_bp
from routes.docs_routes import docs_bp
from utils.responses import error, ok


def create_app(env=None):
    env = env or os.getenv("FLASK_ENV", "development")
    app = Flask(__name__)
    app.config.from_object(config_by_name[env])

    register_db(app)

    db_path = app.config["DATABASE_PATH"]
    if app.config.get("TESTING") and db_path != ":memory:" and os.path.exists(db_path):
        os.remove(db_path)

    init_db(app)

    app.register_blueprint(contacto_bp)
    app.register_blueprint(docs_bp)

    @app.get("/api/health")
    def health():
        return ok({"estado": "up"}, mensaje="Agenda Personal API funcionando")

    @app.errorhandler(404)
    def not_found(_e):
        return error("Recurso no encontrado", status=404)

    @app.errorhandler(405)
    def method_not_allowed(_e):
        return error("Método no permitido para este recurso", status=405)

    @app.errorhandler(500)
    def internal_error(_e):
        return error("Error interno del servidor", status=500)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=app.config["DEBUG"])
