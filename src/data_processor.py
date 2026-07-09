import json


def cargar_inventario_local(ruta_archivo):
    """
    Carga el inventario local desde un archivo JSON.

    Args:
        ruta_archivo (str): Ruta del archivo JSON.

    Returns:
        list: Lista de dispositivos encontrados en el inventario.
    """
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        inventario = datos.get("inventario", [])

        if not inventario:
            print("No se encontraron dispositivos en el inventario local.")
            return []

        return inventario

    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {ruta_archivo}.")
        return []

    except json.JSONDecodeError:
        print("Error: El archivo JSON tiene un formato incorrecto.")
        return []

    except Exception as error:
        print(f"Error inesperado al leer el inventario: {error}")
        return []


def mostrar_dispositivos(dispositivos):
    """
    Muestra en consola la lista de dispositivos del inventario.

    Args:
        dispositivos (list): Lista de dispositivos de red.
    """
    if not dispositivos:
        print("No hay dispositivos para mostrar.")
        return

    print("\nInventario de dispositivos de red:")
    print("-" * 80)

    for dispositivo in dispositivos:
        print(f"ID: {dispositivo.get('id')}")
        print(f"Nombre: {dispositivo.get('nombre')}")
        print(f"Tipo: {dispositivo.get('tipo')}")
        print(f"IP: {dispositivo.get('ip')}")
        print(f"Ubicación: {dispositivo.get('ubicacion')}")
        print(f"Estado: {dispositivo.get('estado')}")
        print(f"Sistema Operativo: {dispositivo.get('sistema_operativo')}")
        print(f"Última revisión: {dispositivo.get('ultima_revision')}")
        print("-" * 80)
