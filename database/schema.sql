-- Esquema de la Agenda Personal
-- Entidades: personas (datos-persona), correos, telefonos

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS personas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre_completo   TEXT NOT NULL,
    numero_documento  TEXT NOT NULL UNIQUE,
    direccion         TEXT,
    created_at        TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at        TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS correos (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    persona_id          INTEGER NOT NULL,
    correo_electronico  TEXT NOT NULL,
    FOREIGN KEY (persona_id) REFERENCES personas (id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS telefonos (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    persona_id        INTEGER NOT NULL,
    numero_telefono   TEXT NOT NULL,
    FOREIGN KEY (persona_id) REFERENCES personas (id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_correos_persona_id ON correos (persona_id);
CREATE INDEX IF NOT EXISTS idx_telefonos_persona_id ON telefonos (persona_id);
