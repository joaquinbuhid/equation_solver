"""Utilidades para menús interactivos con selección por números"""
from rich.console import Console
from rich.prompt import Prompt
from rich.table import Table


def numbered_menu(title: str, options: list, default_index: int = None) -> str:
    """
    Crea un menú con selección por números o por texto

    Args:
        title: Título del menú
        options: Lista de opciones (ej: ["derivada", "integral", "limite", "atras"])
        default_index: Índice de la opción por defecto (0-based)

    Returns:
        La opción seleccionada (texto)

    Ejemplo:
        >>> opcion = numbered_menu("¿Qué hacer?", ["opcion1", "opcion2", "salir"], default_index=2)
        # Muestra:
        # 1. opcion1
        # 2. opcion2
        # 3. salir
        # > 1
        # Retorna: "opcion1"
    """
    console = Console()

    # Mostrar opciones numeradas
    table = Table(show_header=False, box=None, padding=(0, 2))
    table.add_column("Número", style="cyan bold")
    table.add_column("Opción", style="green")

    for i, option in enumerate(options, 1):
        marker = " (default)" if default_index is not None and i == default_index + 1 else ""
        table.add_row(f"{i}.", f"{option}{marker}")

    console.print(table)

    # Crear mapa de números a opciones
    num_to_option = {str(i): opt for i, opt in enumerate(options, 1)}

    # También permitir selección por nombre
    valid_inputs = list(num_to_option.keys()) + options

    # Determinar default
    default_value = None
    if default_index is not None:
        default_value = options[default_index]

    # Prompt
    while True:
        if default_value:
            user_input = Prompt.ask(f"\n[bold yellow]{title}[/bold yellow] [dim](número o nombre)[/dim]",
                                   default=default_value)
        else:
            user_input = Prompt.ask(f"\n[bold yellow]{title}[/bold yellow] [dim](número o nombre)[/dim]")

        # Si es un número, convertir a opción
        if user_input in num_to_option:
            return num_to_option[user_input]
        # Si es una opción válida, retornar
        elif user_input in options:
            return user_input
        else:
            console.print(f"[red]❌ Opción inválida. Elige un número (1-{len(options)}) o el nombre de la opción.[/red]")
