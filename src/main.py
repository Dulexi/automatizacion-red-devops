import os
from api_client import obtener_inventario_api, probar_error_api
from data_processor import (
    buscar_dispositivos,
    cargar_inventario_local,
    contar_por_estado,
    exportar_inventario_csv,
    mostrar_conteo_estado,
    mostrar_dispositivos
)
from utils import mostrar_titulo, pausar, limpiar_pantalla


RUTA_INVENTARIO = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "inventario_local.json"
    )
)

RUTA_CSV = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "inventario_exportado.csv"
    )
)


def mostrar_menu():
    """Muestra el menú principal del sistema."""
    mostrar_titulo("Sistema de Inventario de Red")
    print("1. Mostrar inventario local JSON")
    print("2. Buscar dispositivo")
    print("3. Contar dispositivos por estado")
    print("4. Exportar inventario a CSV")
    print("5. Consultar inventario desde API REST HTTPS")
    print("6. Probar manejo de errores API REST")
    print("0. Salir")


def mostrar_menu_errores_api():
    """Muestra el submenú para probar errores de API REST."""
    mostrar_titulo("Pruebas de errores API REST")
    print("1. Probar error 401 Unauthorized")
    print("2. Probar error 403 Forbidden")
    print("3. Probar error 404 Not Found")
    print("4. Probar error 500 Internal Server Error")
    print("0. Volver al menú principal")


def ejecutar_pruebas_errores_api():
    """Ejecuta el submenú de pruebas de errores API."""
    while True:
        limpiar_pantalla()
        mostrar_menu_errores_api()

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            probar_error_api(401)
            pausar()

        elif opcion == "2":
            probar_error_api(403)
            pausar()

        elif opcion == "3":
            probar_error_api(404)
            pausar()

        elif opcion == "4":
            probar_error_api(500)
            pausar()

        elif opcion == "0":
            break

        else:
            print("\nOpción inválida. Intente nuevamente.")
            pausar()


def ejecutar_sistema():
    """Ejecuta el menú principal del sistema."""
    while True:
        limpiar_pantalla()
        mostrar_menu()

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            dispositivos = cargar_inventario_local(RUTA_INVENTARIO)
            mostrar_dispositivos(dispositivos)
            pausar()

        elif opcion == "2":
            dispositivos = cargar_inventario_local(RUTA_INVENTARIO)
            criterio = input(
                "\nIngrese nombre, IP, tipo, ubicación o estado a buscar: "
            )
            resultados = buscar_dispositivos(dispositivos, criterio)
            mostrar_dispositivos(resultados)
            pausar()

        elif opcion == "3":
            dispositivos = cargar_inventario_local(RUTA_INVENTARIO)
            conteo = contar_por_estado(dispositivos)
            mostrar_conteo_estado(conteo)
            pausar()

        elif opcion == "4":
            dispositivos = cargar_inventario_local(RUTA_INVENTARIO)
            exportar_inventario_csv(dispositivos, RUTA_CSV)
            pausar()

        elif opcion == "5":
            dispositivos = obtener_inventario_api()
            mostrar_dispositivos(dispositivos)
            pausar()

        elif opcion == "6":
            ejecutar_pruebas_errores_api()

        elif opcion == "0":
            print("\nSaliendo del sistema...")
            break

        else:
            print("\nOpción inválida. Intente nuevamente.")
            pausar()


if __name__ == "__main__":
    ejecutar_sistema()
