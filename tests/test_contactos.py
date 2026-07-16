"""
Pruebas de la API de Agenda Personal.

Usa `unittest` (librería estándar) para no depender de paquetes externos
que requieran conexión a internet.

    python3 -m unittest discover -s tests -v
    # o bien, si tienes pytest instalado:
    pytest tests/ -v
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app


def _payload_valido():
    return {
        "nombre_completo": "Juana Pérez Gómez",
        "numero_documento": "1032456789",
        "direccion": "Calle 26 # 45-10, Bogotá",
        "correos": ["juana.perez@mail.com", "jp.trabajo@mail.com"],
        "telefonos": ["3001234567", "6015551234"],
    }


class ContactosTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app("testing")
        self.client = self.app.test_client()

    def test_health(self):
        resp = self.client.get("/api/health")
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(resp.get_json()["exito"])

    def test_crear_contacto_exitoso(self):
        resp = self.client.post("/api/contactos", json=_payload_valido())
        self.assertEqual(resp.status_code, 201)
        data = resp.get_json()["data"]
        self.assertEqual(data["nombre_completo"], "Juana Pérez Gómez")
        self.assertEqual(len(data["correos"]), 2)
        self.assertEqual(len(data["telefonos"]), 2)

    def test_crear_contacto_sin_correos_falla(self):
        payload = _payload_valido()
        payload["correos"] = []
        resp = self.client.post("/api/contactos", json=payload)
        self.assertEqual(resp.status_code, 422)

    def test_crear_contacto_documento_duplicado(self):
        self.client.post("/api/contactos", json=_payload_valido())
        resp = self.client.post("/api/contactos", json=_payload_valido())
        self.assertEqual(resp.status_code, 409)

    def test_listar_contactos(self):
        self.client.post("/api/contactos", json=_payload_valido())
        resp = self.client.get("/api/contactos")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(len(resp.get_json()["data"]), 1)

    def test_obtener_contacto(self):
        creado = self.client.post("/api/contactos", json=_payload_valido()).get_json()["data"]
        resp = self.client.get(f"/api/contactos/{creado['id']}")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.get_json()["data"]["id"], creado["id"])

    def test_obtener_contacto_inexistente(self):
        resp = self.client.get("/api/contactos/999")
        self.assertEqual(resp.status_code, 404)

    def test_actualizar_contacto(self):
        creado = self.client.post("/api/contactos", json=_payload_valido()).get_json()["data"]
        resp = self.client.put(
            f"/api/contactos/{creado['id']}",
            json={"telefonos": ["3009999999"]},
        )
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()["data"]
        self.assertEqual(data["telefonos"], ["3009999999"])
        self.assertEqual(data["nombre_completo"], "Juana Pérez Gómez")

    def test_eliminar_contacto(self):
        creado = self.client.post("/api/contactos", json=_payload_valido()).get_json()["data"]
        resp = self.client.delete(f"/api/contactos/{creado['id']}")
        self.assertEqual(resp.status_code, 200)

        resp_get = self.client.get(f"/api/contactos/{creado['id']}")
        self.assertEqual(resp_get.status_code, 404)


if __name__ == "__main__":
    unittest.main()
