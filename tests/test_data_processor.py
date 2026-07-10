import os
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_PATH))

from data_processor import (
    buscar_dispositivos,
    cargar_inventario_local,
    contar_por_estado,
    exportar_inventario_csv
)


class TestDataProcessor(unittest.TestCase):
    """Pruebas unitarias para el procesamiento de datos del inventario."""

    def setUp(self):
        """Prepara datos de prueba antes de cada test."""
        self.dispositivos = [
            {
                "id": 1,
                "nombre": "Router-Core-01",
                "tipo": "Router",
                "ip": "192.168.10.1",
                "ubicacion": "Data Center",
                "estado": "activo",
                "sistema_operativo": "Cisco IOS XE",
                "ultima_revision": "2026-07-08"
            },
            {
                "id": 2,
                "nombre": "Firewall-Perimetral-01",
                "tipo": "Firewall",
                "ip": "192.168.20.1",
                "ubicacion": "Data Center",
                "estado": "inactivo",
                "sistema_operativo": "FortiOS",
                "ultima_revision": "2026-07-07"
            },
            {
                "id": 3,
                "nombre": "Servidor-Monitoreo-01",
                "tipo": "Servidor",
                "ip": "192.168.40.5",
                "ubicacion": "Data Center",
                "estado": "mantenimiento",
                "sistema_operativo": "Ubuntu Server",
                "ultima_revision": "2026-07-06"
            }
        ]

    def test_cargar_inventario_local(self):
        """Valida que el archivo JSON local se lea correctamente."""
        ruta_json = PROJECT_ROOT / "data" / "inventario_local.json"
        inventario = cargar_inventario_local(str(ruta_json))

        self.assertIsInstance(inventario, list)
        self.assertGreater(len(inventario), 0)
        self.assertIn("nombre", inventario[0])

    def test_buscar_dispositivo_por_nombre(self):
        """Valida la búsqueda de dispositivos por nombre."""
        resultados = buscar_dispositivos(self.dispositivos, "Router")

        self.assertEqual(len(resultados), 1)
        self.assertEqual(resultados[0]["nombre"], "Router-Core-01")

    def test_buscar_dispositivo_por_estado(self):
        """Valida la búsqueda de dispositivos por estado."""
        resultados = buscar_dispositivos(self.dispositivos, "activo")

        self.assertGreaterEqual(len(resultados), 1)

    def test_busqueda_sin_resultados(self):
        """Valida que una búsqueda sin coincidencias retorne lista vacía."""
        resultados = buscar_dispositivos(self.dispositivos, "NoExiste")

        self.assertEqual(resultados, [])

    def test_contar_por_estado(self):
        """Valida el conteo de dispositivos por estado."""
        conteo = contar_por_estado(self.dispositivos)

        self.assertEqual(conteo["activo"], 1)
        self.assertEqual(conteo["inactivo"], 1)
        self.assertEqual(conteo["mantenimiento"], 1)

    def test_exportar_inventario_csv(self):
        """Valida que el inventario se exporte correctamente a CSV."""
        with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as archivo:
            ruta_temporal = archivo.name

        resultado = exportar_inventario_csv(self.dispositivos, ruta_temporal)

        self.assertTrue(resultado)
        self.assertTrue(os.path.exists(ruta_temporal))

        with open(ruta_temporal, "r", encoding="utf-8") as archivo_csv:
            contenido = archivo_csv.read()

        self.assertIn("Router-Core-01", contenido)
        self.assertIn("Firewall-Perimetral-01", contenido)

        os.remove(ruta_temporal)


if __name__ == "__main__":
    unittest.main()
