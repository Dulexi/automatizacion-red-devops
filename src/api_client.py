import requests


API_URL = "https://jsonplaceholder.typicode.com/users"
API_ERROR_URL = "https://httpbin.org/status"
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


def interpretar_codigo_estado(codigo_estado):
    """
    Interpreta códigos HTTP comunes y propone una solución.

    Args:
        codigo_estado (int): Código HTTP recibido desde la API.

    Returns:
        str: Mensaje explicativo para el usuario.
    """
    mensajes = {
        200: "Solicitud exitosa. La API respondió correctamente.",
        401: (
            "401 Unauthorized: la solicitud no está autenticada. "
            "Solución: verificar token, API Key, usuario o contraseña."
        ),
        403: (
            "403 Forbidden: el servidor entendió la solicitud, "
            "pero no permite el acceso. Solución: revisar permisos o roles."
        ),
        404: (
            "404 Not Found: el recurso solicitado no existe. "
            "Solución: verificar endpoint, URL o identificador del recurso."
        ),
        500: (
            "500 Internal Server Error: ocurrió un error en el servidor. "
            "Solución: revisar logs del servidor o intentar nuevamente."
        )
    }

    return mensajes.get(
        codigo_estado,
        f"Código HTTP {codigo_estado}: respuesta no contemplada por el sistema."
    )


def obtener_headers():
    """
    Genera headers para las solicitudes HTTP.

    Returns:
        dict: Headers utilizados en las solicitudes REST.
    """
    return {
        "Accept": "application/json",
        "User-Agent": "automatizacion-red-devops/1.0",
        "X-API-Key": "demo-devops-key"
    }


def obtener_inventario_api():
    """
    Consulta una API REST sobre HTTPS y obtiene datos para el inventario.

    Returns:
        list: Lista de dispositivos generados desde la respuesta de la API.
    """
    try:
        respuesta = requests.get(
            API_URL,
            headers=obtener_headers(),
            timeout=TIMEOUT
        )

        print(f"Código de respuesta HTTP: {respuesta.status_code}")
        print(interpretar_codigo_estado(respuesta.status_code))

        if respuesta.status_code == 200:
            datos_api = respuesta.json()
            dispositivos = convertir_usuarios_a_dispositivos(datos_api)
            print("Consulta API realizada correctamente mediante HTTPS.")
            return dispositivos

        return []

    except requests.exceptions.Timeout:
        print("Error: La solicitud a la API excedió el tiempo de espera.")
        print("Solución: validar conectividad o aumentar el tiempo de espera.")
        return []

    except requests.exceptions.ConnectionError:
        print("Error: No se pudo establecer conexión con la API.")
        print("Solución: revisar conexión a internet, DNS o URL del servicio.")
        return []

    except requests.exceptions.RequestException as error:
        print(f"Error general en la solicitud API: {error}")
        print("Solución: revisar configuración de la solicitud HTTP.")
        return []


def probar_error_api(codigo_estado):
    """
    Ejecuta una solicitud a HTTPBin para simular un código HTTP de error.

    Args:
        codigo_estado (int): Código HTTP a simular.

    Returns:
        int: Código HTTP recibido.
    """
    codigos_permitidos = [401, 403, 404, 500]

    if codigo_estado not in codigos_permitidos:
        print("Código no permitido para esta prueba.")
        print("Solo se permiten los códigos 401, 403, 404 y 500.")
        return None

    url_prueba = f"{API_ERROR_URL}/{codigo_estado}"

    try:
        respuesta = requests.get(
            url_prueba,
            headers=obtener_headers(),
            timeout=TIMEOUT
        )

        print("\nPrueba de error API REST HTTPS")
        print("-" * 50)
        print(f"Endpoint probado: {url_prueba}")
        print(f"Código HTTP recibido: {respuesta.status_code}")
        print(interpretar_codigo_estado(respuesta.status_code))
        print("-" * 50)

        return respuesta.status_code

    except requests.exceptions.Timeout:
        print("Error: La solicitud de prueba excedió el tiempo de espera.")
        return None

    except requests.exceptions.ConnectionError:
        print("Error: No se pudo conectar al servicio de prueba.")
        return None

    except requests.exceptions.RequestException as error:
        print(f"Error general durante la prueba API: {error}")
        return None
