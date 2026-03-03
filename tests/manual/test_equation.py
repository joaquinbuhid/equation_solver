#!/usr/bin/env python3
"""Test script para resolver ecuación específica"""

import sympy as sp
from parser.input_parser import InputParser
from parser.equation_classifier import EquationClassifier
from solvers.exponential_solver import ExponentialSolver
from rich.console import Console
from rich.panel import Panel

console = Console()

# Ecuación a resolver
equation_str = "(10^x + 10^x + 10^x)/(20^x + 20^x + 20^x) = 100"

console.print(Panel.fit(
    f"[bold cyan]🧮 RESOLVIENDO ECUACIÓN[/bold cyan]\n\n"
    f"[yellow]{equation_str}[/yellow]",
    border_style="cyan"
))

# Parse
parser = InputParser()
left_expr, right_expr, variables = parser.parse(equation_str)

console.print(f"\n[green]✓[/green] Ecuación parseada correctamente")
console.print(f"  Variables: {variables}")

# Classify
classifier = EquationClassifier()
eq_type = classifier.classify(left_expr, right_expr, variables)

console.print(f"\n[green]✓[/green] Tipo de ecuación: [cyan]{eq_type}[/cyan]")

# Solve
if eq_type == 'exponential':
    solver = ExponentialSolver()
    result = solver.solve(left_expr, right_expr, variables)

    console.print(f"\n[bold cyan]{'='*70}[/bold cyan]")
    console.print(f"[bold cyan]SOLUCIÓN PASO A PASO[/bold cyan]")
    console.print(f"[bold cyan]{'='*70}[/bold cyan]\n")

    for step in result['steps']:
        console.print(f"[bold yellow]{step['title']}[/bold yellow]")
        console.print(f"[white]{step['content']}[/white]")
        if step['explanation']:
            console.print(f"[dim]{step['explanation']}[/dim]")
        console.print()

    console.print(f"[bold cyan]{'='*70}[/bold cyan]")
    console.print(f"[bold green]✅ SOLUCIONES FINALES[/bold green]")
    console.print(f"[bold cyan]{'='*70}[/bold cyan]\n")

    for i, sol in enumerate(result['solutions'], 1):
        console.print(f"[bold]{i}. x = {sol}[/bold]")
        try:
            decimal = float(sol.evalf(15))
            console.print(f"   [yellow]x ≈ {decimal:.15f}[/yellow]")
        except:
            pass
        console.print()

    if result.get('graph'):
        console.print(f"\n[green]📊 Gráfica generada:[/green] {result['graph']}")
else:
    console.print(f"[yellow]Tipo de ecuación no soportado: {eq_type}[/yellow]")
