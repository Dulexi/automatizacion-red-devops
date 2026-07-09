import os
from data_processor import cargar_inventario_local, mostrar_dispositivos
from utils import mostrar_titulo, pausar, limpiar_pantalla


RUTA_INVENTARIO = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "inventario_local.json"
)


def mostrar_menu():
    """Muestra el menú principal del sistema."""
    mostrar_titulo("Sistema de Inventario de Red")
    print("1. Mostrar inventario local JSON")
    print("0. Salir")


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

        elif opcion == "0":
            print("\nSaliendo del sistema...")
            break

        else:
            print("\nOpción inválida. Intente nuevamente.")
            pausar()


if __name__ == "__main__":
    ejecutar_sistema()
