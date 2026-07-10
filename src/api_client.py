import requests


API_URL = "https://jsonplaceholder.typicode.com/users"
TIMEOUT = 10


def convertir_usuarios_a_dispositivos(usuarios):
    """
    Convierte usuarios de la API en dispositivos simulados de red.

    Args:
        usuarios (list): Lista de usuarios obtenidos desde la API.

    Returns:
        list: Lista de dispositivos de red simulados.
    """
    dispositivos = []
    tipos = ["Router", "Switch", "Firewall", "Access Point", "Servidor"]
    estados = ["activo", "activo", "inactivo", "mantenimiento"]

    for indice, usuario in enumerate(usuarios, start=1):
        dispositivo = {
            "id": usuario.get("id", indice),
            "nombre": f"API-Device-{indice:02d}",
            "tipo": tipos[indice % len(tipos)],
            "ip": f"10.0.0.{indice}",
            "ubicacion": usuario.get("address", {}).get("city", "No definida"),
            "estado": estados[indice % len(estados)],
            "sistema_operativo": "Sistema gestionado vía API",
            "ultima_revision": "Consulta REST HTTPS"
        }
        dispositivos.append(dispositivo)

    return dispositivos


def obtener_inventario_api():
    """
    Consulta una API REST sobre HTTPS y obtiene datos para el inventario.

    Returns:
        list: Lista de dispositivos generados desde la respuesta de la API.
    """
    headers = {
        "Accept": "application/json",
        "User-Agent": "automatizacion-red-devops/1.0",
        "X-API-Key": "demo-devops-key"
    }

    try:
        respuesta = requests.get(API_URL, headers=headers, timeout=TIMEOUT)

        if respuesta.status_code == 200:
            datos_api = respuesta.json()
            dispositivos = convertir_usuarios_a_dispositivos(datos_api)
            print("Consulta API realizada correctamente mediante HTTPS.")
            print(f"Código de respuesta HTTP: {respuesta.status_code}")
            return dispositivos

        print(f"Error al consultar API. Código HTTP: {respuesta.status_code}")
        return []

    except requests.exceptions.Timeout:
        print("Error: La solicitud a la API excedió el tiempo de espera.")
        return []

    except requests.exceptions.ConnectionError:
        print("Error: No se pudo establecer conexión con la API.")
        return []

    except requests.exceptions.RequestException as error:
        print(f"Error general en la solicitud API: {error}")
        return []
