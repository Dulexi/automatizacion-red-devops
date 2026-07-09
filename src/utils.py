import os


def mostrar_titulo(titulo):
    """Muestra un título con formato en consola."""
    print("\n" + "=" * 60)
    print(titulo.center(60))
    print("=" * 60)


def pausar():
    """Pausa la ejecución hasta que el usuario presione Enter."""
    input("\nPresiona Enter para continuar...")


def limpiar_pantalla():
    """Limpia la pantalla de la terminal."""
    os.system("clear")
