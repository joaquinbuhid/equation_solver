"""Utilidades para guardar gráficas de manera organizada"""
import os
import webbrowser
import re
import subprocess
import sys


def is_termux() -> bool:
    """
    Detecta si el código se está ejecutando en Termux

    Returns:
        True si está en Termux, False en caso contrario
    """
    # Verificar si existe el comando termux-open
    try:
        result = subprocess.run(['which', 'termux-open'],
                               capture_output=True,
                               text=True,
                               timeout=2)
        return result.returncode == 0
    except:
        return False


def sanitize_filename(name: str, max_length: int = 50) -> str:
    """
    Sanitiza un string para usarlo como nombre de archivo

    Args:
        name: String a sanitizar
        max_length: Longitud máxima del nombre

    Returns:
        String sanitizado y seguro para usar como nombre de archivo
    """
    # Reemplazar operadores matemáticos con palabras
    replacements = {
        '+': 'mas',
        '-': 'menos',
        '*': 'por',
        '/': 'div',
        '^': 'exp',
        '**': 'exp',
        '=': 'igual',
        '(': '',
        ')': '',
        '[': '',
        ']': '',
        '{': '',
        '}': '',
        ' ': '_',
        '__': '_'
    }

    result = name
    for old, new in replacements.items():
        result = result.replace(old, new)

    # Eliminar caracteres no alfanuméricos (excepto _ y .)
    result = re.sub(r'[^\w\-_\.]', '', result)

    # Eliminar guiones bajos múltiples
    result = re.sub(r'_+', '_', result)

    # Limitar longitud
    if len(result) > max_length:
        result = result[:max_length]

    # Eliminar guión bajo al inicio o final
    result = result.strip('_')

    return result


def get_plot_path(filename: str) -> str:
    """
    Retorna la ruta completa para guardar una gráfica en el directorio output/graphs

    Args:
        filename: Nombre del archivo (ej: 'derivada.png')

    Returns:
        Ruta completa del archivo (ej: 'output/graphs/derivada.png')
    """
    output_dir = 'output/graphs'
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, filename)


def open_plot_in_browser(filename: str, method: str = None) -> bool:
    """
    Abre una gráfica usando el método especificado

    Args:
        filename: Ruta al archivo de gráfica
        method: Método de apertura ('auto', 'termux', 'browser', 'ask')
                Si es None, usa la configuración global

    Returns:
        True si se abrió exitosamente, False en caso contrario
    """
    try:
        # Convertir a ruta absoluta
        abs_path = os.path.abspath(filename)

        # Detectar si estamos en Termux
        in_termux = is_termux()

        # Si no se especifica método, usar configuración global
        if method is None:
            from utils.config import config
            method = config.plot_open_method

        # Determinar método a usar
        if method == 'auto':
            method = 'termux' if in_termux else 'browser'
        elif method == 'ask':
            # Preguntar al usuario
            print("\n¿Cómo deseas abrir la gráfica?")
            print("1. termux-open (recomendado para Termux)")
            print("2. Navegador web (webbrowser)")
            choice = input("Selecciona una opción (1/2): ").strip()
            method = 'termux' if choice == '1' else 'browser'

        # Abrir según el método
        if method == 'termux' and in_termux:
            # Construir comando en una sola línea
            command = f"termux-open '{abs_path}'"
            print(f"\nComando para abrir la gráfica:")
            print(f"  {command}")
            print()

            # Ejecutar termux-open
            result = subprocess.run(['termux-open', abs_path],
                                   capture_output=True,
                                   text=True,
                                   timeout=5)

            if result.returncode == 0:
                print("Gráfica abierta con termux-open")
                return True
            else:
                print(f"Error al abrir con termux-open: {result.stderr}")
                # Fallback al navegador
                print("Intentando abrir con navegador web...")
                webbrowser.open('file://' + abs_path)
                return True
        else:
            # Usar navegador web
            webbrowser.open('file://' + abs_path)
            print(f"Gráfica abierta en navegador: file://{abs_path}")
            return True

    except Exception as e:
        print(f"Error al abrir gráfica: {e}")
        # Imprimir comando manual como último recurso
        abs_path = os.path.abspath(filename)
        if is_termux():
            print(f"\nIntenta ejecutar manualmente:")
            print(f"  termux-open '{abs_path}'")
        else:
            print(f"\nRuta del archivo: {abs_path}")
        return False
