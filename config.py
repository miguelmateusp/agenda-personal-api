import os
import tempfile

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    """Configuración base de la aplicación."""
    DEBUG = False
    TESTING = False
    DATABASE_PATH = os.path.join(BASE_DIR, "agenda.db")


class DevelopmentConfig(Config):
    DEBUG = True


class TestingConfig(Config):
    TESTING = True
    DATABASE_PATH = os.path.join(tempfile.gettempdir(), "agenda_test.db")


class ProductionConfig(Config):
    DEBUG = False


config_by_name = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}
