#!/usr/bin/env python3
"""Análisis de expresión trigonométrica"""

import sympy as sp
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

# Expresión original
expression_str = "[(40+x)*tan(x)]/[x*tan(x)]"

console.print(Panel.fit(
    f"[bold cyan]🔬 ANÁLISIS DE EXPRESIÓN[/bold cyan]\n\n"
    f"[yellow]{expression_str}[/yellow]",
    border_style="cyan"
))

# Definir variables
x = sp.Symbol('x', real=True)

# Parsear la expresión
# Interpretando tagx como tan(x)
numerator = (40 + x) * sp.tan(x)
denominator = x * sp.tan(x)
expression = numerator / denominator

console.print(f"\n[bold green]PASO 1: EXPRESIÓN PARSEADA[/bold green]")
console.print(f"[yellow]Numerador:[/yellow] {numerator}")
console.print(f"[yellow]Denominador:[/yellow] {denominator}")
console.print(f"[yellow]Expresión completa:[/yellow] {expression}\n")

# Simplificar
simplified = sp.simplify(expression)
console.print(f"[bold green]PASO 2: SIMPLIFICACIÓN[/bold green]")
console.print(f"[cyan]Expresión simplificada:[/cyan] {simplified}")

# Factorizar
factored = sp.factor(simplified)
console.print(f"[cyan]Expresión factorizada:[/cyan] {factored}\n")

# Análisis algebraico
console.print(f"[bold green]PASO 3: ANÁLISIS ALGEBRAICO[/bold green]")
console.print("[dim]Al simplificar (40+x)*tan(x) / (x*tan(x)):[/dim]")
console.print("[dim]• Cancelamos tan(x) en numerador y denominador[/dim]")
console.print("[dim]• Resultado: (40+x)/x[/dim]")
console.print("[dim]• Separamos: 40/x + x/x = 40/x + 1[/dim]\n")

# Expandir
expanded = sp.expand(simplified)
console.print(f"[cyan]Forma expandida:[/cyan] {expanded}\n")

# Evaluar en algunos puntos
console.print(f"[bold green]PASO 4: EVALUACIÓN EN PUNTOS ESPECÍFICOS[/bold green]")

table = Table(title="Valores de la expresión")
table.add_column("x", style="cyan")
table.add_column("f(x) = (40+x)/x", style="yellow")
table.add_column("Forma decimal", style="green")

test_points = [1, 2, 4, 5, 8, 10, 20, 40]

for point in test_points:
    value = simplified.subs(x, point)
    decimal_value = float(value)
    table.add_row(str(point), str(value), f"{decimal_value:.6f}")

console.print(table)
console.print()

# Si queremos resolver ecuaciones con esta expresión
console.print(f"[bold cyan]{'='*70}[/bold cyan]")
console.print(f"[bold green]POSIBLES ECUACIONES A RESOLVER[/bold green]")
console.print(f"[bold cyan]{'='*70}[/bold cyan]\n")

equations_to_solve = [
    ("f(x) = 0", 0),
    ("f(x) = 1", 1),
    ("f(x) = 2", 2),
    ("f(x) = 5", 5),
    ("f(x) = 10", 10),
]

for eq_name, value in equations_to_solve:
    console.print(f"[yellow]{eq_name}:[/yellow] (40+x)/x = {value}")

    equation = simplified - value
    try:
        solutions = sp.solve(equation, x)

        if solutions:
            console.print(f"[green]  ✓ Solución(es):[/green]")
            for sol in solutions:
                console.print(f"    • x = {sol}")
                try:
                    decimal = float(sol.evalf())
                    console.print(f"      x ≈ {decimal:.10f}")
                except:
                    pass

            # Verificar
            if solutions:
                verification = simplified.subs(x, solutions[0])
                console.print(f"[dim]    Verificación: f({solutions[0]}) = {verification}[/dim]")
        else:
            console.print(f"[red]  ✗ No hay soluciones reales[/red]")
    except Exception as e:
        console.print(f"[red]  ✗ Error: {str(e)[:50]}[/red]")

    console.print()

# Análisis gráfico
console.print(f"[bold green]PASO 5: INFORMACIÓN ADICIONAL[/bold green]")
console.print(f"[cyan]Dominio:[/cyan] x ≠ 0 (no definida en x=0)")
console.print(f"[cyan]Rango:[/cyan] (-∞, +∞)")
console.print(f"[cyan]Asíntota vertical:[/cyan] x = 0")
console.print(f"[cyan]Asíntota horizontal:[/cyan] y = 1 (cuando x → ±∞)")
console.print(f"[cyan]Intersección con eje y:[/cyan] No tiene (x=0 no está en el dominio)")
console.print(f"[cyan]Intersección con eje x:[/cyan] x = -40 (cuando f(x) = 0)\n")

# Derivada
derivative = sp.diff(simplified, x)
console.print(f"[bold green]PASO 6: DERIVADA[/bold green]")
console.print(f"[cyan]f'(x) =[/cyan] {derivative}")
console.print(f"[cyan]Simplificada:[/cyan] {sp.simplify(derivative)}\n")

# Integral
integral = sp.integrate(simplified, x)
console.print(f"[bold green]PASO 7: INTEGRAL[/bold green]")
console.print(f"[cyan]∫ f(x) dx =[/cyan] {integral} + C\n")

# Gráfica
console.print(f"[bold green]PASO 8: GENERANDO GRÁFICA...[/bold green]")

try:
    import matplotlib.pyplot as plt
    import numpy as np

    # Valores x (evitando x=0)
    x_neg = np.linspace(-50, -0.5, 200)
    x_pos = np.linspace(0.5, 50, 200)

    # Calcular y
    y_neg = (40 + x_neg) / x_neg
    y_pos = (40 + x_pos) / x_pos

    # Crear gráfica
    plt.figure(figsize=(12, 8))

    plt.plot(x_neg, y_neg, 'b-', linewidth=2, label='f(x) = (40+x)/x')
    plt.plot(x_pos, y_pos, 'b-', linewidth=2)

    # Asíntotas
    plt.axvline(x=0, color='r', linestyle='--', alpha=0.5, label='Asíntota vertical (x=0)')
    plt.axhline(y=1, color='g', linestyle='--', alpha=0.5, label='Asíntota horizontal (y=1)')

    # Puntos especiales
    plt.plot(-40, 0, 'ro', markersize=10, label='Intersección eje x (-40, 0)')

    plt.grid(True, alpha=0.3)
    plt.xlabel('x', fontsize=12)
    plt.ylabel('f(x)', fontsize=12)
    plt.title('Gráfica de f(x) = (40+x)/x = 40/x + 1', fontsize=14, fontweight='bold')
    plt.legend(fontsize=10)
    plt.xlim(-50, 50)
    plt.ylim(-5, 10)

    # Guardar
    filename = 'expression_analysis.png'
    plt.savefig(filename, dpi=150, bbox_inches='tight')
    plt.close()

    console.print(f"[green]✓ Gráfica guardada:[/green] {filename}\n")
except Exception as e:
    console.print(f"[red]✗ Error al generar gráfica: {str(e)}[/red]\n")

# Resumen final
console.print(f"[bold cyan]{'='*70}[/bold cyan]")
console.print(f"[bold yellow]📊 RESUMEN[/bold yellow]")
console.print(f"[bold cyan]{'='*70}[/bold cyan]\n")

console.print(f"[bold]Expresión original:[/bold] [(40+x)*tan(x)] / [x*tan(x)]")
console.print(f"[bold]Expresión simplificada:[/bold] (40+x)/x = 40/x + 1")
console.print(f"[bold]Forma más simple:[/bold] 1 + 40/x\n")

console.print("[green]Propiedades clave:[/green]")
console.print("  • La tangente se cancela completamente")
console.print("  • La expresión se reduce a una función racional simple")
console.print("  • No depende de funciones trigonométricas en su forma simplificada")
console.print("  • Es una hipérbola desplazada verticalmente\n")

console.print("[yellow]Valores notables:[/yellow]")
console.print("  • f(1) = 41")
console.print("  • f(10) = 5")
console.print("  • f(40) = 2")
console.print("  • f(-40) = 0")
console.print("  • f(∞) = 1\n")
