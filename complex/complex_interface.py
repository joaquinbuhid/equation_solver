"""Interfaz para el módulo de números complejos"""
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table
from utils.menu_helper import numbered_menu
from complex.complex_calculator import ComplexCalculator
from complex.complex_solver import ComplexSolver

class ComplexInterface:
    """Interfaz para números complejos"""

    def __init__(self):
        self.console = Console()
        self.calculator = ComplexCalculator()
        self.solver = ComplexSolver()

    def run(self):
        """Menú principal"""
        while True:
            self.console.print("\n[bold cyan]╔═══════════════════════════════════════╗[/bold cyan]")
            self.console.print("[bold cyan]║  🌀 MÓDULO DE NÚMEROS COMPLEJOS      ║[/bold cyan]")
            self.console.print("[bold cyan]╚═══════════════════════════════════════╝[/bold cyan]\n")

            self.console.print("[yellow]🧮 OPERACIONES:[/yellow]")
            self.console.print("  • [cyan]sumar[/cyan]        - Sumar números complejos")
            self.console.print("  • [cyan]restar[/cyan]       - Restar números complejos")
            self.console.print("  • [cyan]multiplicar[/cyan] - Multiplicar números complejos")
            self.console.print("  • [cyan]dividir[/cyan]     - Dividir números complejos")
            self.console.print("  • [cyan]conjugado[/cyan]   - Conjugado de un número complejo")
            self.console.print("  • [cyan]modulo[/cyan]      - Módulo (magnitud)")
            self.console.print("  • [cyan]argumento[/cyan]   - Argumento (ángulo)")

            self.console.print("\n[yellow]🔄 CONVERSIONES:[/yellow]")
            self.console.print("  • [cyan]a-polar[/cyan]       - Rectangular → Polar")
            self.console.print("  • [cyan]a-rectangular[/cyan] - Polar → Rectangular")

            self.console.print("\n[yellow]⚡ AVANZADO:[/yellow]")
            self.console.print("  • [cyan]potencia[/cyan]    - Potencia de número complejo")
            self.console.print("  • [cyan]raices[/cyan]      - Raíces n-ésimas")
            self.console.print("  • [cyan]resolver[/cyan]    - Resolver ecuación con soluciones complejas")

            self.console.print("\n[yellow]📚 RECURSOS:[/yellow]")
            self.console.print("  • [cyan]ejemplos[/cyan]    - Ver ejemplos")
            self.console.print("  • [cyan]teoria[/cyan]      - Teoría de números complejos")
            self.console.print("  • [cyan]atras[/cyan]       - Volver\n")

            option = numbered_menu(
                "¿Qué deseas hacer?",
                ["sumar", "restar", "multiplicar", "dividir", "conjugado",
                 "modulo", "argumento", "a-polar", "a-rectangular",
                 "potencia", "raices", "resolver", "ejemplos", "teoria", "atras"],
                default_index=14
            )

            if option == "atras":
                break
            elif option == "sumar":
                self._add()
            elif option == "restar":
                self._subtract()
            elif option == "multiplicar":
                self._multiply()
            elif option == "dividir":
                self._divide()
            elif option == "conjugado":
                self._conjugate()
            elif option == "modulo":
                self._modulus()
            elif option == "argumento":
                self._argument()
            elif option == "a-polar":
                self._to_polar()
            elif option == "a-rectangular":
                self._to_rectangular()
            elif option == "potencia":
                self._power()
            elif option == "raices":
                self._roots()
            elif option == "resolver":
                self._solve_equation()
            elif option == "ejemplos":
                self._show_examples()
            elif option == "teoria":
                self._show_theory()

    def _add(self):
        """Sumar números complejos"""
        self.console.print("\n[bold yellow]═══ SUMA DE NÚMEROS COMPLEJOS ═══[/bold yellow]\n")
        self.console.print("[yellow]💡 Formato: a+bi (ej: 3+4i, 2-5i, -1+2i)[/yellow]\n")

        z1 = Prompt.ask("[cyan]Primer número (z₁)[/cyan]")
        z2 = Prompt.ask("[cyan]Segundo número (z₂)[/cyan]")

        result = self.calculator.add(z1, z2)
        self._show_steps(result['steps'])
        self.console.print(f"\n[bold green]✅ Resultado: {result['result']}[/bold green]\n")

    def _subtract(self):
        """Restar números complejos"""
        self.console.print("\n[bold yellow]═══ RESTA DE NÚMEROS COMPLEJOS ═══[/bold yellow]\n")
        self.console.print("[yellow]💡 Formato: a+bi (ej: 3+4i, 2-5i, -1+2i)[/yellow]\n")

        z1 = Prompt.ask("[cyan]Primer número (z₁)[/cyan]")
        z2 = Prompt.ask("[cyan]Segundo número (z₂)[/cyan]")

        result = self.calculator.subtract(z1, z2)
        self._show_steps(result['steps'])
        self.console.print(f"\n[bold green]✅ Resultado: {result['result']}[/bold green]\n")

    def _multiply(self):
        """Multiplicar números complejos"""
        self.console.print("\n[bold yellow]═══ MULTIPLICACIÓN DE NÚMEROS COMPLEJOS ═══[/bold yellow]\n")
        self.console.print("[yellow]💡 Formato: a+bi (ej: 3+4i, 2-5i, -1+2i)[/yellow]\n")

        z1 = Prompt.ask("[cyan]Primer número (z₁)[/cyan]")
        z2 = Prompt.ask("[cyan]Segundo número (z₂)[/cyan]")

        result = self.calculator.multiply(z1, z2)
        self._show_steps(result['steps'])
        self.console.print(f"\n[bold green]✅ Resultado: {result['result']}[/bold green]\n")

    def _divide(self):
        """Dividir números complejos"""
        self.console.print("\n[bold yellow]═══ DIVISIÓN DE NÚMEROS COMPLEJOS ═══[/bold yellow]\n")
        self.console.print("[yellow]💡 Formato: a+bi (ej: 3+4i, 2-5i, -1+2i)[/yellow]\n")

        z1 = Prompt.ask("[cyan]Numerador (z₁)[/cyan]")
        z2 = Prompt.ask("[cyan]Denominador (z₂)[/cyan]")

        result = self.calculator.divide(z1, z2)

        if 'error' in result:
            self.console.print(f"[red]❌ Error: {result['error']}[/red]")
            return

        self._show_steps(result['steps'])
        self.console.print(f"\n[bold green]✅ Resultado: {result['result']}[/bold green]\n")

    def _conjugate(self):
        """Conjugado de un número complejo"""
        self.console.print("\n[bold yellow]═══ CONJUGADO ═══[/bold yellow]\n")
        self.console.print("[yellow]💡 Formato: a+bi (ej: 3+4i, 2-5i, -1+2i)[/yellow]\n")

        z = Prompt.ask("[cyan]Número complejo (z)[/cyan]")

        result = self.calculator.conjugate(z)
        self._show_steps(result['steps'])
        self.console.print(f"\n[bold green]✅ Conjugado: {result['result']}[/bold green]\n")

    def _modulus(self):
        """Módulo de un número complejo"""
        self.console.print("\n[bold yellow]═══ MÓDULO (MAGNITUD) ═══[/bold yellow]\n")
        self.console.print("[yellow]💡 Formato: a+bi (ej: 3+4i, 2-5i, -1+2i)[/yellow]\n")

        z = Prompt.ask("[cyan]Número complejo (z)[/cyan]")

        result = self.calculator.modulus(z)
        self._show_steps(result['steps'])
        self.console.print(f"\n[bold green]✅ Módulo: |z| = {result['numeric']:.6f}[/bold green]\n")

    def _argument(self):
        """Argumento de un número complejo"""
        self.console.print("\n[bold yellow]═══ ARGUMENTO (ÁNGULO) ═══[/bold yellow]\n")
        self.console.print("[yellow]💡 Formato: a+bi (ej: 3+4i, 2-5i, -1+2i)[/yellow]\n")

        z = Prompt.ask("[cyan]Número complejo (z)[/cyan]")

        result = self.calculator.argument(z)
        self._show_steps(result['steps'])
        self.console.print(f"\n[bold green]✅ Argumento: θ = {result['degrees']:.2f}° = {result['radians']:.6f} rad[/bold green]\n")

    def _to_polar(self):
        """Convertir a forma polar"""
        self.console.print("\n[bold yellow]═══ RECTANGULAR → POLAR ═══[/bold yellow]\n")
        self.console.print("[yellow]💡 Formato: a+bi (ej: 3+4i, 2-5i, -1+2i)[/yellow]\n")

        z = Prompt.ask("[cyan]Número complejo (z)[/cyan]")

        result = self.calculator.polar_form(z)
        self._show_steps(result['steps'])

        self.console.print(f"\n[bold green]✅ Forma polar:[/bold green]")
        self.console.print(f"[green]   r = {result['modulus_numeric']:.6f}[/green]")
        self.console.print(f"[green]   θ = {result['argument_deg']:.2f}° = {result['argument_rad']:.6f} rad[/green]")
        self.console.print(f"[green]   z = {result['modulus_numeric']:.6f}∠{result['argument_deg']:.2f}°[/green]\n")

    def _to_rectangular(self):
        """Convertir a forma rectangular"""
        self.console.print("\n[bold yellow]═══ POLAR → RECTANGULAR ═══[/bold yellow]\n")

        r = Prompt.ask("[cyan]Módulo (r)[/cyan]")

        unit = Prompt.ask(
            "[cyan]Unidad del ángulo[/cyan]",
            choices=["degrees", "radians"],
            default="degrees"
        )

        theta = Prompt.ask(f"[cyan]Argumento (θ en {unit})[/cyan]")

        result = self.calculator.rectangular_form(r, theta, unit)
        self._show_steps(result['steps'])

        self.console.print(f"\n[bold green]✅ Forma rectangular:[/bold green]")
        self.console.print(f"[green]   z = {result['result_str']}[/green]\n")

    def _power(self):
        """Potencia de un número complejo"""
        self.console.print("\n[bold yellow]═══ POTENCIA ═══[/bold yellow]\n")
        self.console.print("[yellow]💡 Formato: a+bi (ej: 3+4i, 2-5i, -1+2i)[/yellow]\n")

        z = Prompt.ask("[cyan]Número complejo (z)[/cyan]")
        n = Prompt.ask("[cyan]Exponente (n)[/cyan]", default="2")

        result = self.calculator.power(z, n)
        self._show_steps(result['steps'])
        self.console.print(f"\n[bold green]✅ Resultado: {result['result']}[/bold green]\n")

    def _roots(self):
        """Raíces n-ésimas"""
        self.console.print("\n[bold yellow]═══ RAÍCES N-ÉSIMAS ═══[/bold yellow]\n")
        self.console.print("[yellow]💡 Formato: a+bi (ej: 3+4i, 2-5i, -1+2i)[/yellow]\n")

        z = Prompt.ask("[cyan]Número complejo (z)[/cyan]")
        n = Prompt.ask("[cyan]Índice de la raíz (n)[/cyan]", default="2")

        result = self.calculator.roots(z, n)
        self._show_steps(result['steps'])

        self.console.print(f"\n[bold green]✅ {n} raíces encontradas[/bold green]\n")

    def _solve_equation(self):
        """Resolver ecuación con soluciones complejas"""
        self.console.print("\n[bold yellow]═══ RESOLVER ECUACIÓN ═══[/bold yellow]\n")
        self.console.print("[yellow]Ejemplos:[/yellow]")
        self.console.print("  [green]x^2 + 1 = 0[/green]  (soluciones: ±i)")
        self.console.print("  [green]x^2 + 4*x + 5 = 0[/green]  (soluciones complejas)")
        self.console.print("  [green]x^3 - 1 = 0[/green]  (raíces cúbicas de 1)\n")

        equation = Prompt.ask("[cyan]Ecuación[/cyan]")

        try:
            # Parsear ecuación
            if '=' in equation:
                left_str, right_str = equation.split('=')
                import sympy as sp
                left = sp.sympify(left_str.replace('i', 'I'))
                right = sp.sympify(right_str.replace('i', 'I'))
            else:
                import sympy as sp
                left = sp.sympify(equation.replace('i', 'I'))
                right = sp.sympify('0')

            # Obtener variables
            variables = left.free_symbols | right.free_symbols

            # Resolver
            result = self.solver.solve(left, right, variables)
            self._show_steps(result['steps'])

            # Mostrar gráfica si existe
            if result.get('graph'):
                self.console.print(f"\n[bold green]📊 Gráfica generada:[/bold green]")
                self.console.print(f"   [cyan]{result['graph']}[/cyan]")
                self.console.print(f"[dim]Para ver: termux-open {result['graph']}[/dim]\n")

        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")

    def _show_steps(self, steps):
        """Muestra pasos"""
        for i, step in enumerate(steps, 1):
            self.console.print(f"[bold cyan]Paso {i}: {step['title']}[/bold cyan]")
            panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
            self.console.print(panel)
            self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")

    def _show_examples(self):
        """Mostrar ejemplos"""
        examples = """
[bold cyan]📖 EJEMPLOS DE NÚMEROS COMPLEJOS[/bold cyan]

[yellow]Operaciones básicas:[/yellow]
  • (3+4i) + (2-i) = 5+3i
  • (3+4i) - (2-i) = 1+5i
  • (3+4i) × (2-i) = 10+5i
  • (3+4i) / (2-i) = 0.4+2.2i

[yellow]Propiedades:[/yellow]
  • Conjugado de 3+4i = 3-4i
  • |3+4i| = 5
  • arg(3+4i) ≈ 53.13°

[yellow]Forma polar:[/yellow]
  • 3+4i = 5∠53.13° = 5·e^(i·0.927)
  • 5∠90° = 5i

[yellow]Potencias:[/yellow]
  • i² = -1
  • i³ = -i
  • i⁴ = 1
  • (1+i)² = 2i

[yellow]Raíces:[/yellow]
  • √i = ±(√2/2 + i√2/2)
  • Raíces cúbicas de 1: 1, (-1+i√3)/2, (-1-i√3)/2

[yellow]Ecuaciones:[/yellow]
  • x² + 1 = 0  →  x = ±i
  • x² + 4x + 5 = 0  →  x = -2±i
  • x³ = 1  →  x = 1, (-1±i√3)/2
        """
        self.console.print(Panel(examples, border_style="blue"))

    def _show_theory(self):
        """Mostrar teoría"""
        theory = """
[bold cyan]📚 TEORÍA DE NÚMEROS COMPLEJOS[/bold cyan]

[yellow]¿Qué son los números complejos?[/yellow]
Los números complejos extienden los números reales para incluir
soluciones a ecuaciones como x² + 1 = 0.

[yellow]Definición:[/yellow]
Un número complejo z tiene la forma:
  z = a + bi

Donde:
  • a = parte real (Re(z))
  • b = parte imaginaria (Im(z))
  • i = unidad imaginaria (i² = -1)

[yellow]Representación geométrica:[/yellow]
Los números complejos se representan en el plano complejo:
  • Eje horizontal: parte real
  • Eje vertical: parte imaginaria
  • z = a+bi se representa como punto (a,b)

[yellow]Forma polar:[/yellow]
  z = r·e^(iθ) = r(cos(θ) + i·sin(θ))

Donde:
  • r = |z| = √(a² + b²) (módulo)
  • θ = arg(z) = arctan(b/a) (argumento)

[yellow]Operaciones:[/yellow]
  • Suma: (a+bi) + (c+di) = (a+c) + (b+d)i
  • Resta: (a+bi) - (c+di) = (a-c) + (b-d)i
  • Multiplicación: (a+bi)(c+di) = (ac-bd) + (ad+bc)i
  • División: usa el conjugado del denominador

[yellow]Conjugado:[/yellow]
  • z̄ = a - bi (cambiar signo de parte imaginaria)
  • z·z̄ = |z|² = a² + b²

[yellow]Fórmula de De Moivre:[/yellow]
  (r·e^(iθ))^n = r^n·e^(i·n·θ)

Útil para potencias y raíces.

[yellow]Raíces n-ésimas:[/yellow]
Un número complejo z tiene n raíces n-ésimas distintas,
distribuidas uniformemente en un círculo.

[yellow]Aplicaciones:[/yellow]
  • Resolver ecuaciones polinomiales
  • Análisis de circuitos eléctricos
  • Procesamiento de señales
  • Mecánica cuántica
  • Fractales (conjunto de Mandelbrot)
        """
        self.console.print(Panel(theory, border_style="green"))
