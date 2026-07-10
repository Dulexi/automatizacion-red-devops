import sys
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_PATH))

from api_client import (
    convertir_usuarios_a_dispositivos,
    interpretar_codigo_estado
)


class TestApiClient(unittest.TestCase):
    """Pruebas unitarias para funciones relacionadas con API REST."""

    def test_interpretar_codigo_200(self):
        """Valida interpretación de código HTTP 200."""
        mensaje = interpretar_codigo_estado(200)

        self.assertIn("Solicitud exitosa", mensaje)

    def test_interpretar_codigo_401(self):
        """Valida interpretación de error HTTP 401."""
        mensaje = interpretar_codigo_estado(401)

        self.assertIn("401 Unauthorized", mensaje)
        self.assertIn("token", mensaje)

    def test_interpretar_codigo_403(self):
        """Valida interpretación de error HTTP 403."""
        mensaje = interpretar_codigo_estado(403)

        self.assertIn("403 Forbidden", mensaje)
        self.assertIn("permisos", mensaje)

    def test_interpretar_codigo_404(self):
        """Valida interpretación de error HTTP 404."""
        mensaje = interpretar_codigo_estado(404)

        self.assertIn("404 Not Found", mensaje)
        self.assertIn("endpoint", mensaje)

    def test_interpretar_codigo_500(self):
        """Valida interpretación de error HTTP 500."""
        mensaje = interpretar_codigo_estado(500)

        self.assertIn("500 Internal Server Error", mensaje)
        self.assertIn("logs", mensaje)

    def test_interpretar_codigo_no_contemplado(self):
        """Valida interpretación de un código HTTP no contemplado."""
        mensaje = interpretar_codigo_estado(418)

        self.assertIn("Código HTTP 418", mensaje)

    def test_convertir_usuarios_a_dispositivos(self):
        """Valida conversión de usuarios API a dispositivos simulados."""
        usuarios_api = [
            {
                "id": 1,
                "name": "Usuario Demo",
                "address": {
                    "city": "Lima"
                }
            }
        ]

        dispositivos = convertir_usuarios_a_dispositivos(usuarios_api)

        self.assertEqual(len(dispositivos), 1)
        self.assertEqual(dispositivos[0]["id"], 1)
        self.assertIn("API-Device", dispositivos[0]["nombre"])
        self.assertEqual(dispositivos[0]["ubicacion"], "Lima")


if __name__ == "__main__":
    unittest.main()
