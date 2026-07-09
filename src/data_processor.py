import csv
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


def buscar_dispositivos(dispositivos, criterio):
    """
    Busca dispositivos por nombre, tipo, IP, ubicación o estado.

    Args:
        dispositivos (list): Lista de dispositivos.
        criterio (str): Texto ingresado por el usuario.

    Returns:
        list: Lista de dispositivos que coinciden con la búsqueda.
    """
    if not dispositivos:
        print("No hay dispositivos disponibles para buscar.")
        return []

    if not criterio:
        print("Debe ingresar un criterio de búsqueda.")
        return []

    criterio = criterio.lower()
    resultados = []

    for dispositivo in dispositivos:
        nombre = str(dispositivo.get("nombre", "")).lower()
        tipo = str(dispositivo.get("tipo", "")).lower()
        ip = str(dispositivo.get("ip", "")).lower()
        ubicacion = str(dispositivo.get("ubicacion", "")).lower()
        estado = str(dispositivo.get("estado", "")).lower()

        if (
            criterio in nombre
            or criterio in tipo
            or criterio in ip
            or criterio in ubicacion
            or criterio in estado
        ):
            resultados.append(dispositivo)

    return resultados


def contar_por_estado(dispositivos):
    """
    Cuenta los dispositivos agrupados por estado.

    Args:
        dispositivos (list): Lista de dispositivos.

    Returns:
        dict: Diccionario con el conteo por estado.
    """
    conteo = {
        "activo": 0,
        "inactivo": 0,
        "mantenimiento": 0
    }

    if not dispositivos:
        return conteo

    for dispositivo in dispositivos:
        estado = str(dispositivo.get("estado", "")).lower()

        if estado in conteo:
            conteo[estado] += 1
        else:
            conteo[estado] = 1

    return conteo


def mostrar_conteo_estado(conteo):
    """
    Muestra el conteo de dispositivos por estado.

    Args:
        conteo (dict): Diccionario con cantidad por estado.
    """
    print("\nConteo de dispositivos por estado:")
    print("-" * 40)

    for estado, cantidad in conteo.items():
        print(f"{estado.capitalize()}: {cantidad}")

    print("-" * 40)


def exportar_inventario_csv(dispositivos, ruta_csv):
    """
    Exporta el inventario de dispositivos a un archivo CSV.

    Args:
        dispositivos (list): Lista de dispositivos.
        ruta_csv (str): Ruta del archivo CSV de salida.

    Returns:
        bool: True si se exportó correctamente, False si ocurrió un error.
    """
    if not dispositivos:
        print("No hay dispositivos para exportar.")
        return False

    encabezados = [
        "id",
        "nombre",
        "tipo",
        "ip",
        "ubicacion",
        "estado",
        "sistema_operativo",
        "ultima_revision"
    ]

    try:
        with open(ruta_csv, "w", newline="", encoding="utf-8") as archivo_csv:
            escritor = csv.DictWriter(archivo_csv, fieldnames=encabezados)
            escritor.writeheader()
            escritor.writerows(dispositivos)

        print(f"Inventario exportado correctamente en: {ruta_csv}")
        return True

    except PermissionError:
        print("Error: No se tienen permisos para escribir el archivo CSV.")
        return False

    except Exception as error:
        print(f"Error inesperado al exportar CSV: {error}")
        return False
