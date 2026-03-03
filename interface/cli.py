"""CLI restaurado con TODA la funcionalidad + mejoras conceptuales"""
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from utils.menu_helper import numbered_menu
from parser.input_parser import InputParser
from parser.equation_classifier import EquationClassifier
from solvers.linear_solver import LinearSolver
from solvers.quadratic_solver import QuadraticSolver
from solvers.cubic_solver import CubicSolver
from solvers.polynomial_solver import PolynomialSolver
from solvers.exponential_solver import ExponentialSolver
from solvers.logarithmic_solver import LogarithmicSolver
from solvers.trigonometric_solver import TrigonometricSolver
from solvers.rational_solver import RationalSolver
from solvers.nonlinear_solver import NonlinearSolver
from interface.output_formatter import OutputFormatter
from utils.converter import MathConverter
from matrix.matrix_interface import MatrixInterface
from calculus.calculus_interface import CalculusInterface
from trigonometry.trig_interface import TrigInterface
from functions.functions_interface import FunctionsInterface
from systems.systems_interface import SystemsInterface
from interface.equation_to_function_connector import EquationFunctionConnector
from complex.complex_interface import ComplexInterface
from complex.complex_solver import ComplexSolver
import sympy as sp

class EquationSolverCLI:
    def __init__(self):
        self.console = Console()
        self.parser = InputParser()
        self.classifier = EquationClassifier()
        self.formatter = OutputFormatter()
        self.converter = MathConverter()
        self.matrix_interface = MatrixInterface()
        self.calculus_interface = CalculusInterface()
        self.trig_interface = TrigInterface()
        self.functions_interface = FunctionsInterface()
        self.systems_interface = SystemsInterface()
        self.complex_interface = ComplexInterface()
        self.eq_func_connector = EquationFunctionConnector()
        
        self.solvers = {
            'linear': LinearSolver(),
            'quadratic': QuadraticSolver(),
            'cubic': CubicSolver(),
            'polynomial': PolynomialSolver(),
            'exponential': ExponentialSolver(),
            'logarithmic': LogarithmicSolver(),
            'trigonometric': TrigonometricSolver(),
            'rational': RationalSolver(),
            'nonlinear': NonlinearSolver(),
            'complex': ComplexSolver()
        }
        
        self.commands = [
            'salir', 'exit', 'q', 'quit',
            'ejemplos', 'ej', 'examples',
            'ayuda', 'h', 'help', '?',
            'convertir', 'converter', 'conv',
            'matrices', 'matriz', 'matrix',
            'calculo', 'calc', 'derivada', 'integral', 'limite',
            'trigonometria', 'trig',
            'funciones', 'func', 'exponencial', 'logaritmica',
            'conceptos', 'diferencias',
            'sistemas', 'systems',
            'complejos', 'complex', 'numeros-complejos'
        ]
    
    def run(self):
        """Menú principal restaurado con TODA la funcionalidad"""
        self.show_banner()

        while True:
            try:
                self.console.print("\n[bold cyan]╔════════════════════════════════════════════════╗[/bold cyan]")
                self.console.print("[bold cyan]║           MENÚ PRINCIPAL                       ║[/bold cyan]")
                self.console.print("[bold cyan]╚════════════════════════════════════════════════╝[/bold cyan]\n")

                self.console.print("[bold yellow]🧮 ECUACIONES:[/bold yellow]")
                self.console.print("[dim]  • Escribe directamente (ej: x^2 - 5*x + 6 = 0)[/dim]")

                self.console.print("\n[bold yellow]📐 MÓDULOS DE MATEMÁTICAS:[/bold yellow]")
                self.console.print("[cyan]  • calculo[/cyan]        - Derivadas, integrales, límites")
                self.console.print("[cyan]  • trigonometria[/cyan] - Funciones trig, identidades, hiperbólicas")
                self.console.print("[cyan]  • funciones[/cyan]     - Análisis completo de funciones")
                self.console.print("[cyan]  • complejos[/cyan]     - Números complejos, operaciones, plano complejo")

                self.console.print("\n[bold yellow]🔢 ÁLGEBRA LINEAL:[/bold yellow]")
                self.console.print("[cyan]  • matrices[/cyan]      - Sistemas, operaciones, determinantes")
                self.console.print("[cyan]  • sistemas[/cyan]      - Sistemas de ecuaciones lineales y no lineales")

                self.console.print("\n[bold yellow]🔧 HERRAMIENTAS:[/bold yellow]")
                self.console.print("[cyan]  • convertir[/cyan]     - Conversor matemático (fracciones, radianes)")

                self.console.print("\n[bold yellow]📚 AYUDA E INFORMACIÓN:[/bold yellow]")
                self.console.print("[cyan]  • ejemplos[/cyan]      - Ver ejemplos de uso")
                self.console.print("[cyan]  • ayuda[/cyan]         - Sistema de ayuda completo")
                self.console.print("[cyan]  • conceptos[/cyan]     - Funciones vs expresiones vs ecuaciones")

                self.console.print("\n[bold yellow]🚪 SALIR:[/bold yellow]")
                self.console.print("[cyan]  • salir[/cyan]         - Cerrar el programa\n")
                
                user_input = Prompt.ask("\n[bold cyan]>[/bold cyan]")
                
                cmd = user_input.strip().lower()
                
                # ═══════════════════════════════════════════════════
                # COMANDOS BÁSICOS
                # ═══════════════════════════════════════════════════
                
                if cmd in ['salir', 'exit', 'q', 'quit']:
                    self.console.print("\n[yellow]👋 ¡Hasta luego![/yellow]")
                    break
                
                elif cmd in ['ejemplos', 'ej', 'examples']:
                    self.show_examples()
                    continue
                
                elif cmd in ['ayuda', 'h', 'help', '?']:
                    self.show_help()
                    continue
                
                elif cmd in ['conceptos', 'diferencias']:
                    self.show_concepts_guide()
                    continue
                
                # ═══════════════════════════════════════════════════
                # MÓDULOS PRINCIPALES (TODOS RESTAURADOS)
                # ═══════════════════════════════════════════════════
                
                elif cmd in ['convertir', 'converter', 'conv']:
                    self.console.print("\n[yellow]🔢 Abriendo conversor matemático...[/yellow]")
                    self.show_converter()
                    continue
                
                elif cmd in ['matrices', 'matriz', 'matrix']:
                    self.console.print("\n[magenta]🔢 Abriendo módulo de matrices...[/magenta]")
                    self.matrix_interface.run()
                    continue
                elif cmd in ['sistemas', 'systems']:
                    self.console.print("\n[magenta]🔢 Abriendo módulo de sistemas...")
                    self.systems_interface.run()
                    continue
                
                elif cmd in ['funciones', 'func', 'exponencial', 'logaritmica']:
                    self.console.print("\n[green]📈 Abriendo módulo de funciones exponenciales/logarítmicas...[/green]")
                    self.functions_interface.run()
                    continue
                
                elif cmd in ['trigonometria', 'trig']:
                    self.console.print("\n[green]📐 Abriendo módulo de trigonometría...[/green]")
                    self.trig_interface.run()
                    continue
                
                elif cmd in ['calculo', 'calc', 'derivada', 'integral', 'limite']:
                    self.console.print("\n[green]📐 Abriendo módulo de cálculo...[/green]")
                    self.calculus_interface.run()
                    continue

                elif cmd in ['complejos', 'complex', 'numeros-complejos']:
                    self.console.print("\n[magenta]🌀 Abriendo módulo de números complejos...[/magenta]")
                    self.complex_interface.run()
                    continue

                # ═══════════════════════════════════════════════════
                # RESOLVER ECUACIONES (como antes)
                # ═══════════════════════════════════════════════════
                else:
                    # Si no tiene '=', agregar '= 0' automáticamente
                    if '=' not in user_input.strip():
                        # Verificar que parece ser una expresión matemática
                        if self._looks_like_math(user_input.strip()):
                            self.console.print(f"[yellow]💡 Interpretando como: {user_input.strip()} = 0[/yellow]")
                            user_input = f"{user_input.strip()} = 0"
                        else:
                            self.console.print(f"[red]❌ No reconozco el comando '{cmd}'[/red]")
                            self.console.print("[yellow]💡 Para ecuaciones usa '=' o escribe: ayuda[/yellow]")
                            continue
                    
                    # Resolver ecuación
                    self.solve_equation(user_input.strip())
                
            except KeyboardInterrupt:
                self.console.print("\n[yellow]👋 ¡Hasta luego![/yellow]")
                break
            except ValueError as e:
                self.console.print(f"[red]❌ {e}[/red]")
            except Exception as e:
                self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _looks_like_math(self, text):
        """Verifica si parece una expresión matemática"""
        math_indicators = ['+', '-', '*', '/', '^', '(', ')', 'x', 'y', 'z', 'sin', 'cos', 'tan', 'log', 'exp', 'sqrt']
        has_math = any(indicator in text.lower() for indicator in math_indicators)
        is_command = text.lower() in self.commands
        return has_math and not is_command
    
    def show_concepts_guide(self):
        """Guía mejorada de conceptos (NUEVA)"""
        guide = """
[bold cyan]📚 CONCEPTOS CLAVE: FUNCIONES vs EXPRESIONES vs ECUACIONES[/bold cyan]

[bold yellow]📊 FUNCIÓN:[/bold yellow] [green]f(x) = x² + 2x + 1[/green]
• Se puede GRAFICAR → [cyan]Módulo 'calculo' > derivada/integral[/cyan]
• Tiene dominio y rango
• Describe una relación: cada x da una y
• [cyan]Ejemplo: f(x) = x² - 4[/cyan]

[bold yellow]🔢 EXPRESIÓN:[/bold yellow] [green]x² + 2x + 1[/green]  
• Se puede EVALUAR para valores específicos
• Se SIMPLIFICA → [cyan]Módulo 'convertir'[/cyan]
• NO se grafica por sí sola
• [cyan]Ejemplo: x² - 4 = (x-2)(x+2)[/cyan]

[bold yellow]⚖️ ECUACIÓN:[/bold yellow] [green]x² + 2x + 1 = 0[/green]
• Se RESUELVE para encontrar valores de x → [cyan]Escribir directamente[/cyan]
• Tiene soluciones específicas
• [cyan]Ejemplo: x² - 4 = 0 → x = ±2[/cyan]

[bold red]💡 TODOS LOS MÓDULOS SIGUEN FUNCIONANDO IGUAL[/bold red]
        """
        self.console.print(Panel(guide, border_style="blue"))
    
    def show_converter(self):
        """Herramienta de conversión (RESTAURADA COMPLETA)"""
        self.console.print("\n[bold cyan]🔢 CONVERSOR MATEMÁTICO[/bold cyan]\n")
        self.console.print("[yellow]💡 Aquí trabajas con EXPRESIONES matemáticas[/yellow]\n")

        conversion_type = numbered_menu(
            "¿Qué quieres convertir?",
            ["fraccion", "radianes", "expresion", "atras"],
            default_index=3
        )
        
        if conversion_type == "atras":
            return
        
        if conversion_type == "fraccion":
            self.convert_fraction()
        elif conversion_type == "radianes":
            self.convert_radians()
        elif conversion_type == "expresion":
            self.convert_expression()
    
    def convert_fraction(self):
        """Convierte fracción a decimal (RESTAURADO)"""
        self.console.print("\n[yellow]Ejemplos: 1/2, 3/4, 22/7[/yellow]")
        frac_str = Prompt.ask("[cyan]Fracción[/cyan]")
        
        try:
            fraction = sp.sympify(frac_str)
            result = self.converter.fraction_to_decimal(fraction, precision=10)
            
            self.console.print(f"\n[bold green]═══ CONVERSIÓN ═══[/bold green]\n")
            
            for step in result['steps']:
                self.console.print(f"[bold cyan]{step['title']}[/bold cyan]")
                panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
                self.console.print(panel)
                self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")
            
            table = Table(title="📊 Resumen")
            table.add_column("Forma", style="cyan")
            table.add_column("Valor", style="green")
            
            table.add_row("Fracción", result['original'])
            table.add_row("Decimal", f"{result['decimal']:.10f}")
            
            self.console.print(table)
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def convert_radians(self):
        """Convierte radianes a grados (RESTAURADO)"""
        self.console.print("\n[yellow]Ejemplos: pi/2, pi/4, 1.5708[/yellow]")
        rad_str = Prompt.ask("[cyan]Radianes[/cyan]")
        
        try:
            radians = sp.sympify(rad_str.replace('pi', str(sp.pi)))
            result = self.converter.radians_to_degrees(radians)
            
            self.console.print(f"\n[bold green]═══ CONVERSIÓN ═══[/bold green]\n")
            
            for step in result['steps']:
                self.console.print(f"[bold cyan]{step['title']}[/bold cyan]")
                panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
                self.console.print(panel)
                self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")
            
            if result['degrees'] is not None:
                table = Table(title="📊 Resumen")
                table.add_column("Unidad", style="cyan")
                table.add_column("Valor", style="green")
                
                table.add_row("Radianes", f"{result['radians']:.6f}")
                table.add_row("Grados", f"{result['degrees']:.2f}°")
                
                self.console.print(table)
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def convert_expression(self):
        """Convierte expresión general (RESTAURADO)"""
        self.console.print("\n[yellow]Ejemplos: sqrt(2), pi/4, 1/3 + 1/6[/yellow]")
        expr_str = Prompt.ask("[cyan]Expresión[/cyan]")
        
        try:
            expression = sp.sympify(expr_str.replace('pi', str(sp.pi)))
            result = self.converter.simplify_with_pi(expression)
            
            self.console.print(f"\n[bold green]═══ SIMPLIFICACIÓN ═══[/bold green]\n")
            
            for step in result['steps']:
                self.console.print(f"[bold cyan]{step['title']}[/bold cyan]")
                panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
                self.console.print(panel)
                self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")
            
            all_conv = self.converter.all_conversions(expression)
            
            if all_conv['forms']:
                table = Table(title="📊 Todas las formas")
                table.add_column("Tipo", style="cyan")
                table.add_column("Valor", style="green")
                
                for form in all_conv['forms']:
                    table.add_row(form['type'], form['value'])
                
                self.console.print(table)
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def solve_equation(self, equation_str: str):
        """Resolver ecuación CON conexión a análisis de funciones"""
        try:
            left, right, variables = self.parser.parse(equation_str)

            # Verificar si necesita solver complejo
            needs_complex = self.classifier.needs_complex_solver(left, right, variables)

            if needs_complex:
                self.console.print(f"\n[blue]📊 Tipo:[/blue] [magenta bold]Ecuación con soluciones complejas[/magenta bold]")
                self.console.print(f"[yellow]💡 Detectamos que esta ecuación puede tener soluciones complejas[/yellow]")

                # Usar el solver complejo
                result = self.solvers['complex'].solve(left, right, variables)
                self.formatter.display_result(result, 'complex')

                # Mostrar gráfica si existe
                if result.get('graph'):
                    self.console.print(f"\n[bold green]📊 Gráfica del plano complejo:[/bold green]")
                    self.console.print(f"   [cyan]{result['graph']}[/cyan]")
                    self.console.print(f"[dim]Para ver: termux-open {result['graph']}[/dim]")

                return

            # Clasificación normal
            eq_type = self.classifier.classify(left, right, variables)

            self.console.print(f"\n[blue]📊 Tipo:[/blue] [green bold]{eq_type}[/green bold]")

            if eq_type in self.solvers:
                result = self.solvers[eq_type].solve(left, right, variables)
                self.formatter.display_result(result, eq_type)

                # NUEVA FUNCIONALIDAD: Ofrecer análisis de función
                if 'solutions' in result and result['solutions']:
                    self.eq_func_connector.offer_function_analysis(equation_str, result['solutions'])

            else:
                self.console.print(f"[yellow]⚠️  '{eq_type}' no soportado[/yellow]")
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def show_banner(self):
        banner = """
╔═══════════════════════════════════════════════╗
║     🧮 SOLUCIONADOR DE ECUACIONES 🧮          ║
║                                               ║
║  ✨ Ecuaciones paso a paso (9 tipos)          ║
║  📐 Cálculo (derivadas, integrales, límites)  ║
║  📐 Trigonometría completa + hiperbólicas     ║
║  📈 Análisis de funciones                     ║
║  🌀 Números complejos y plano complejo        ║
║  🔢 Matrices y sistemas                       ║
║  🔧 Herramientas matemáticas                  ║
╚═══════════════════════════════════════════════╝
        """
        self.console.print(Panel(banner, style="bold green"))
    
    def show_examples(self):
        examples = """
[bold cyan]📖 EJEMPLOS COMPLETOS[/bold cyan]

[yellow]Ecuaciones (escribir directamente):[/yellow]
  • Lineales: 2*x + 3 = 7
  • Cuadráticas: x^2 - 5*x + 6 = 0
  • Con complejos: x^2 + 1 = 0  →  x = ±i
  • Trigonométricas: sin(x) = 1/2
  • Exponenciales: 2^x = 8

[yellow]Números Complejos (escribe 'complejos'):[/yellow]
  • Operaciones: (3+4i) + (2-i) = 5+3i
  • División: (3+4i) / (2-i)
  • Forma polar: 3+4i = 5∠53.13°
  • Potencias: (1+i)^2 = 2i
  • Raíces: √i, raíces cúbicas de 1
  • Resolver: x^2 + 4*x + 5 = 0

[yellow]Trigonometría (escribe 'trigonometria'):[/yellow]
  • Básicas: sin(30°), cos(45°), tan(60°)
  • Inversas: arcsin(0.5), arccos(1/2)
  • Hiperbólicas: sinh(1), cosh(2), tanh(0.5)
  • Identidades: sin²(x) + cos²(x) = 1
  • Simplificar: sin(x)*cos(x)/tan(x)

[yellow]Cálculo (escribe 'calculo'):[/yellow]
  • Derivadas: d/dx(x^3 - 2*x^2)
  • Integrales: ∫ x^2 dx
  • Límites: lim(x→0) sin(x)/x

[yellow]Funciones (escribe 'funciones'):[/yellow]
  • Análisis completo: f(x) = x^2 - 4*x + 3
  • Exponenciales: f(x) = 2^x
  • Logarítmicas: f(x) = log(x)
  • Trigonométricas: f(x) = sin(x) + cos(x)
  • Dominio, rango, puntos críticos, gráficas

[yellow]Matrices (escribe 'matrices'):[/yellow]
  • Sistemas 2×2, 3×3
  • Determinante, inversa, multiplicación

[yellow]Sistemas (escribe 'sistemas'):[/yellow]
  • Lineales: 2x + 3y = 7, x - y = 1
  • No lineales: x² + y² = 25, x + y = 7
  • Trigonométricos: sin(x) + cos(y) = 1

[yellow]Conversor (escribe 'convertir'):[/yellow]
  • Fracciones ↔ Decimales
  • Radianes ↔ Grados
  • Simplificar expresiones
        """
        self.console.print(Panel(examples, border_style="blue"))
    
    def show_help(self):
        """Muestra ayuda interactiva completa"""
        while True:
            self.console.print("\n[bold cyan]═══════════════════════════════════════[/bold cyan]")
            self.console.print("[bold cyan]  🆘 SISTEMA DE AYUDA COMPLETO         [/bold cyan]")
            self.console.print("[bold cyan]═══════════════════════════════════════[/bold cyan]\n")

            help_option = numbered_menu(
                "¿Qué sección de ayuda necesitas?",
                [
                    "inicio-rapido",
                    "notacion",
                    "modulos",
                    "ecuaciones",
                    "complejos",
                    "calculo",
                    "trigonometria",
                    "matrices",
                    "sistemas",
                    "conversor",
                    "conceptos",
                    "ejemplos",
                    "solucion-problemas",
                    "comandos",
                    "atras"
                ],
                default_index=14
            )

            if help_option == "atras":
                break
            elif help_option == "inicio-rapido":
                self._help_quick_start()
            elif help_option == "notacion":
                self._help_notation()
            elif help_option == "modulos":
                self._help_modules()
            elif help_option == "ecuaciones":
                self._help_equations()
            elif help_option == "complejos":
                self._help_complex()
            elif help_option == "calculo":
                self._help_calculus()
            elif help_option == "trigonometria":
                self._help_trigonometry()
            elif help_option == "matrices":
                self._help_matrices()
            elif help_option == "sistemas":
                self._help_systems()
            elif help_option == "conversor":
                self._help_converter()
            elif help_option == "conceptos":
                self.show_concepts_guide()
            elif help_option == "ejemplos":
                self.show_examples()
            elif help_option == "solucion-problemas":
                self._help_troubleshooting()
            elif help_option == "comandos":
                self._help_commands()

    def _help_quick_start(self):
        """Inicio rápido"""
        text = """
[bold cyan]🚀 INICIO RÁPIDO[/bold cyan]

[yellow]Cómo usar el sistema:[/yellow]

1. [green]Resolver ecuaciones:[/green]
   Escribe la ecuación directamente:
   [cyan]> x^2 - 5*x + 6 = 0[/cyan]

2. [green]Usar módulos:[/green]
   [cyan]> calculo[/cyan]       → Derivadas, integrales, límites
   [cyan]> trigonometria[/cyan] → Calculadora trigonométrica
   [cyan]> matrices[/cyan]      → Sistemas y operaciones
   [cyan]> sistemas[/cyan]      → Sistemas de ecuaciones
   [cyan]> convertir[/cyan]     → Conversiones matemáticas

3. [green]Comandos rápidos:[/green]
   [cyan]ejemplos[/cyan] - Ver ejemplos
   [cyan]ayuda[/cyan]    - Esta ayuda
   [cyan]salir[/cyan]    - Salir

[yellow]💡 TIPS:[/yellow]
  • Usa * para multiplicar (2*x, no 2x)
  • Usa ^ o ** para potencias (x^2 o x**2)
  • Puedes omitir el "= 0" en ecuaciones
  • Los menús aceptan números o nombres
        """
        self.console.print(Panel(text, border_style="green"))

    def _help_notation(self):
        """Notación matemática"""
        text = """
[bold cyan]📝 NOTACIÓN MATEMÁTICA[/bold cyan]

[yellow]⚠️ REGLAS CRÍTICAS:[/yellow]

[red]1. SIEMPRE usar * para multiplicar:[/red]
   ✅ 2*x
   ✅ 3*x*y
   ✅ (x+1)*(x-1)
   ❌ 2x
   ❌ 3xy
   ❌ (x+1)(x-1)

[red]2. Usar ^ o ** para potencias:[/red]
   ✅ x^2
   ✅ x**2
   ✅ x^(1/2)
   ❌ x²
   ❌ x2

[red]3. Usar paréntesis para claridad:[/red]
   ✅ (x+1)/(x-1)
   ✅ (2*x + 3)/(x - 5)
   ❌ x+1/x-1  (ambiguo)

[yellow]Operadores básicos:[/yellow]
  • Suma: x + 5
  • Resta: x - 3
  • Multiplicación: 2*x
  • División: x / 2
  • Potencia: x^2 o x**2

[yellow]Funciones especiales:[/yellow]
  [green]Trigonométricas:[/green]
    sin(x), cos(x), tan(x)
    asin(x), acos(x), atan(x)
    cot(x), sec(x), csc(x)

  [green]Exponenciales y logarítmicas:[/green]
    exp(x)  → e^x
    log(x)  → Logaritmo base 10
    ln(x)   → Logaritmo natural (base e)

  [green]Otras:[/green]
    sqrt(x) → Raíz cuadrada
    abs(x)  → Valor absoluto
    pi      → Número π
    e       → Número e
        """
        self.console.print(Panel(text, border_style="blue"))

    def _help_modules(self):
        """Módulos disponibles"""
        text = """
[bold cyan]📚 MÓDULOS DEL SISTEMA[/bold cyan]

[yellow]1. ECUACIONES[/yellow]
   Resuelve 9+ tipos de ecuaciones:
   • Lineales (ax + b = 0)
   • Cuadráticas (ax² + bx + c = 0)
   • Cúbicas y polinomiales
   • Exponenciales (2^x = 8)
   • Logarítmicas (log(x) = 2)
   • Trigonométricas (sin(x) = 0.5)
   • Racionales ((x-2)/(x+3) = 0)
   • No lineales
   • Con soluciones complejas (automático)

[yellow]2. NÚMEROS COMPLEJOS[/yellow]
   [cyan]Comando: complejos[/cyan]
   • Operaciones básicas (+, -, ×, ÷)
   • Conjugado, módulo, argumento
   • Forma polar ↔ rectangular
   • Potencias y raíces n-ésimas
   • Resolver ecuaciones complejas
   • Visualización en plano complejo

[yellow]3. CÁLCULO[/yellow]
   [cyan]Comando: calculo[/cyan]
   • Derivadas (cualquier orden)
   • Integrales (indefinidas y definidas)
   • Límites (bilateral, laterales, infinito)

[yellow]4. TRIGONOMETRÍA[/yellow]
   [cyan]Comando: trigonometria[/cyan]
   • Funciones básicas (sin, cos, tan, cot, sec, csc)
   • Funciones inversas (arcsin, arccos, arctan)
   • Funciones hiperbólicas (sinh, cosh, tanh)
   • Funciones hiperbólicas inversas
   • Verificar identidades (150+ identidades)
   • Simplificar expresiones
   • Tabla de valores notables

[yellow]5. FUNCIONES[/yellow]
   [cyan]Comando: funciones[/cyan]
   • Análisis completo de funciones
   • Lineales, cuadráticas, cúbicas, polinomiales
   • Trigonométricas, exponenciales, logarítmicas
   • Racionales y personalizadas
   • Dominio, rango, puntos críticos
   • Gráficas automáticas

[yellow]6. MATRICES[/yellow]
   [cyan]Comando: matrices[/cyan]
   • Resolver sistemas Ax = b
   • Determinante, inversa
   • Multiplicación de matrices

[yellow]7. SISTEMAS[/yellow]
   [cyan]Comando: sistemas[/cyan]
   • Sistemas lineales 2×2, 3×3
   • Sistemas no lineales
   • Sistemas trigonométricos
   • Análisis de múltiples funciones

[yellow]8. CONVERSOR[/yellow]
   [cyan]Comando: convertir[/cyan]
   • Fracciones ↔ Decimales
   • Radianes ↔ Grados
   • Simplificar expresiones
        """
        self.console.print(Panel(text, border_style="green"))

    def _help_equations(self):
        """Ayuda sobre ecuaciones"""
        text = """
[bold cyan]📐 RESOLVER ECUACIONES[/bold cyan]

[yellow]Cómo escribir ecuaciones:[/yellow]

[green]Con signo igual:[/green]
  > x^2 - 5*x + 6 = 0
  > 2*x + 3 = 15
  > sin(x) = 0.5

[green]Sin signo igual (automáticamente = 0):[/green]
  > x^2 - 5*x + 6
  > 2*x + 3 - 15

[yellow]Tipos de ecuaciones:[/yellow]

[green]1. LINEALES:[/green] ax + b = 0
   Ejemplo: 2*x + 3 = 0

[green]2. CUADRÁTICAS:[/green] ax² + bx + c = 0
   Ejemplo: x^2 - 5*x + 6 = 0

[green]3. EXPONENCIALES:[/green] Contienen e^x, a^x
   Ejemplo: 2^x = 8

[green]4. LOGARÍTMICAS:[/green] Contienen log(x), ln(x)
   Ejemplo: log(x) = 2

[green]5. TRIGONOMÉTRICAS:[/green] Contienen sin, cos, tan
   Ejemplo: sin(x) = 0.5

[green]6. RACIONALES:[/green] P(x)/Q(x) = 0
   Ejemplo: (x-2)/(x+3) = 0

[yellow]Características:[/yellow]
  • Solución paso a paso
  • Gráficas automáticas
  • Verificación de soluciones
  • Restricciones de dominio
        """
        self.console.print(Panel(text, border_style="cyan"))

    def _help_complex(self):
        """Ayuda sobre números complejos"""
        text = """
[bold cyan]🌀 MÓDULO DE NÚMEROS COMPLEJOS[/bold cyan]

[yellow]Acceso:[/yellow] [cyan]> complejos[/cyan]

[yellow]¿Qué son los números complejos?[/yellow]
Los números complejos extienden los números reales
para incluir soluciones a ecuaciones como x² + 1 = 0.

[yellow]Formato:[/yellow] z = a + bi
  • a = parte real
  • b = parte imaginaria
  • i = unidad imaginaria (i² = -1)

[yellow]Operaciones disponibles:[/yellow]

[green]1. OPERACIONES BÁSICAS[/green]
   • Suma: (3+4i) + (2-i) = 5+3i
   • Resta: (3+4i) - (2-i) = 1+5i
   • Multiplicación: (3+4i) × (2-i) = 10+5i
   • División: (3+4i) / (2-i) = 0.4+2.2i

[green]2. PROPIEDADES[/green]
   • Conjugado: z̄ = a - bi
   • Módulo: |z| = √(a² + b²)
   • Argumento: arg(z) = arctan(b/a)

[green]3. CONVERSIONES[/green]
   • Rectangular → Polar: 3+4i = 5∠53.13°
   • Polar → Rectangular: 5∠90° = 5i

[green]4. OPERACIONES AVANZADAS[/green]
   • Potencias: (1+i)² = 2i
   • Raíces n-ésimas: √i, ∛1, etc.

[green]5. RESOLVER ECUACIONES[/green]
   • x² + 1 = 0  →  x = ±i
   • x² + 4x + 5 = 0  →  x = -2±i
   • x³ = 1  →  raíces cúbicas de la unidad

[yellow]Visualización:[/yellow]
  • Plano complejo automático
  • Eje real (horizontal)
  • Eje imaginario (vertical)

[yellow]Ejemplos de uso:[/yellow]
  1. Escribe 'complejos' en el menú principal
  2. Elige operación (sumar, restar, etc.)
  3. Ingresa números en formato a+bi
  4. El sistema mostrará:
     - Pasos detallados
     - Resultado exacto
     - Forma polar (si aplica)
     - Visualización (si aplica)

[yellow]Detección automática:[/yellow]
El sistema detecta automáticamente ecuaciones
con soluciones complejas y usa el solver apropiado.
        """
        self.console.print(Panel(text, border_style="magenta"))

    def _help_calculus(self):
        """Ayuda sobre cálculo"""
        text = """
[bold cyan]📊 MÓDULO DE CÁLCULO[/bold cyan]

[yellow]Acceso:[/yellow] [cyan]> calculo[/cyan]

[yellow]1. DERIVADAS[/yellow]
   Calcula derivadas de cualquier orden

   [green]Ejemplos:[/green]
   • x^3 - 2*x^2 + 5*x  →  3x² - 4x + 5
   • sin(x)*cos(x)      →  cos²(x) - sin²(x)
   • exp(x^2)           →  2x·exp(x²)

[yellow]2. INTEGRALES[/yellow]

   [green]Indefinidas:[/green]
   ∫ x^2 dx = x³/3 + C

   [green]Definidas:[/green]
   ∫[0→2] x² dx = 8/3 ≈ 2.667

[yellow]3. LÍMITES[/yellow]

   [green]Tipos:[/green]
   • Bilateral: lim(x→a) f(x)
   • Lateral: lim(x→a⁺) f(x), lim(x→a⁻) f(x)
   • Al infinito: lim(x→∞) f(x)

   [green]Ejemplos:[/green]
   • lim(x→0) sin(x)/x = 1
   • lim(x→∞) (2x² + 1)/(x² - 3) = 2

[yellow]Características:[/yellow]
  • Pasos detallados
  • Reglas aplicadas
  • Gráficas automáticas
  • Verificación de resultados
        """
        self.console.print(Panel(text, border_style="magenta"))

    def _help_trigonometry(self):
        """Ayuda sobre trigonometría"""
        text = """
[bold cyan]📐 MÓDULO DE TRIGONOMETRÍA[/bold cyan]

[yellow]Acceso:[/yellow] [cyan]> trigonometria[/cyan]

[yellow]Funciones disponibles:[/yellow]

[green]1. CALCULADORA[/green]
   Calcula valores de sin, cos, tan, cot, sec, csc
   • Ángulos en grados o radianes
   • Ángulos notables detectados automáticamente

   Ejemplo:
   sin(30°) = 1/2 = 0.5

[green]2. VERIFICAR IDENTIDADES[/green]
   Comprueba identidades trigonométricas

   Ejemplos:
   • sin²(x) + cos²(x) = 1  ✓
   • tan(x) = sin(x)/cos(x)  ✓

[green]3. SIMPLIFICAR[/green]
   Simplifica expresiones trigonométricas

   Ejemplo:
   sin(x)*cos(x)/tan(x) = cos²(x)

[green]4. TABLA DE VALORES[/green]
   Valores notables: 0°, 30°, 45°, 60°, 90°

[green]5. IDENTIDADES COMUNES[/green]
   • Pitagóricas
   • Cocientes
   • Ángulo doble
        """
        self.console.print(Panel(text, border_style="yellow"))

    def _help_matrices(self):
        """Ayuda sobre matrices"""
        text = """
[bold cyan]🔢 MÓDULO DE MATRICES[/bold cyan]

[yellow]Acceso:[/yellow] [cyan]> matrices[/cyan]

[yellow]1. RESOLVER SISTEMAS (Ax = b)[/yellow]

   [green]Dos métodos de entrada:[/green]

   A) Por ecuaciones:
      2*x + 3*y = 8
      4*x - y = 5

   B) Por matriz:
      A: 2 3; 4 -1
      b: 8 5

[yellow]2. OPERACIONES[/yellow]

   [green]Determinante:[/green]
   det(A) = valor

   [green]Inversa:[/green]
   A⁻¹ = matriz inversa

   [green]Multiplicación:[/green]
   A × B = C

[yellow]Formatos aceptados:[/yellow]
   • 2 3; 4 -1
   • [[2,3],[4,-1]]
   • 2 3 / 4 -1

[yellow]Características:[/yellow]
   • Pasos detallados (Cramer, Gauss)
   • Verificación automática
   • Sistemas 2×2, 3×3, n×n
        """
        self.console.print(Panel(text, border_style="blue"))

    def _help_systems(self):
        """Ayuda sobre sistemas"""
        text = """
[bold cyan]🔄 MÓDULO DE SISTEMAS[/bold cyan]

[yellow]Acceso:[/yellow] [cyan]> sistemas[/cyan]

[yellow]Tipos de sistemas:[/yellow]

[green]1. LINEALES 2×2 y 3×3[/green]
   Sistemas de ecuaciones lineales
   Ejemplo: 2x + 3y = 7, x - y = 1

[green]2. NO LINEALES[/green]
   Ecuaciones cuadráticas, círculos, etc.
   Ejemplo: x² + y² = 25, x + y = 7

[green]3. TRIGONOMÉTRICOS[/green]
   Sistemas con sin, cos, tan
   Ejemplo: sin(x) + cos(y) = 1

[green]4. ANÁLISIS MÚLTIPLE[/green]
   Comparar 2 o 3 funciones
   • Intersecciones
   • Comparación de propiedades
   • Gráficas comparativas

[yellow]Métodos de solución:[/yellow]
   • Eliminación de Gauss
   • Métodos matriciales
   • Métodos numéricos
   • Análisis gráfico

[yellow]Características:[/yellow]
   • Múltiples soluciones
   • Gráficas automáticas
   • Verificación
        """
        self.console.print(Panel(text, border_style="cyan"))

    def _help_converter(self):
        """Ayuda sobre conversor"""
        text = """
[bold cyan]🔢 CONVERSOR MATEMÁTICO[/bold cyan]

[yellow]Acceso:[/yellow] [cyan]> convertir[/cyan]

[yellow]Conversiones disponibles:[/yellow]

[green]1. FRACCIÓN ↔ DECIMAL[/green]
   Entrada: 22/7
   Salida: 3.142857...

[green]2. RADIANES ↔ GRADOS[/green]
   Entrada: pi/2
   Salida: 90°

[green]3. SIMPLIFICAR EXPRESIONES[/green]
   Entrada: sqrt(2) + sqrt(8)
   Salida: 3√2 ≈ 4.242641

[yellow]Ejemplos:[/yellow]
   • 1/2 = 0.5
   • pi/4 = 45°
   • sqrt(8) = 2√2

[yellow]Características:[/yellow]
   • Pasos detallados
   • Múltiples formatos de salida
   • Simplificación automática
        """
        self.console.print(Panel(text, border_style="green"))

    def _help_troubleshooting(self):
        """Solución de problemas"""
        text = """
[bold cyan]🔧 SOLUCIÓN DE PROBLEMAS[/bold cyan]

[yellow]Errores comunes:[/yellow]

[red]Error 1: Sintaxis de multiplicación[/red]
   ❌ Input: 2x + 3
   ✅ Correcto: 2*x + 3

[red]Error 2: Potencias[/red]
   ❌ Input: x²
   ✅ Correcto: x^2

[red]Error 3: Fracciones ambiguas[/red]
   ❌ Input: x+1/x-1
   ✅ Correcto: (x+1)/(x-1)

[red]Error 4: Dimensiones de matrices[/red]
   ❌ Vector b: [x, y]  (variables)
   ✅ Correcto: [8, 5]  (números)

[yellow]Mensajes de error:[/yellow]

[green]"No reconozco el comando"[/green]
   → Olvidaste * para multiplicar

[green]"Matrix size mismatch"[/green]
   → Dimensiones incorrectas en b

[green]"Sympify failed"[/green]
   → Sintaxis incorrecta

[green]"División por cero"[/green]
   → Denominador = 0
   → El programa indica restricciones

[yellow]Si tienes problemas:[/yellow]
   1. Verifica la notación (* para multiplicar)
   2. Usa paréntesis para claridad
   3. Revisa los ejemplos
   4. Consulta esta ayuda
        """
        self.console.print(Panel(text, border_style="red"))

    def _help_commands(self):
        """Comandos principales"""
        text = """
[bold cyan]🎯 COMANDOS PRINCIPALES[/bold cyan]

[yellow]Comandos disponibles:[/yellow]

[green]Módulos:[/green]
  [cyan]calculo[/cyan]       → Derivadas, integrales, límites
  [cyan]trigonometria[/cyan] → Calculadora trigonométrica
  [cyan]matrices[/cyan]      → Sistemas y operaciones
  [cyan]sistemas[/cyan]      → Sistemas de ecuaciones
  [cyan]convertir[/cyan]     → Conversiones matemáticas
  [cyan]funciones[/cyan]     → Análisis de funciones

[green]Información:[/green]
  [cyan]ejemplos[/cyan]      → Ver ejemplos
  [cyan]ayuda[/cyan]         → Esta ayuda
  [cyan]conceptos[/cyan]     → Funciones vs expresiones

[green]Control:[/green]
  [cyan]salir[/cyan]         → Salir del programa
  [cyan]q[/cyan]             → Atajo para salir

[green]Atajos:[/green]
  [cyan]calc[/cyan]   → calculo
  [cyan]trig[/cyan]   → trigonometria
  [cyan]conv[/cyan]   → convertir
  [cyan]ej[/cyan]     → ejemplos
  [cyan]h[/cyan]      → ayuda

[yellow]Resolver ecuaciones:[/yellow]
   Escribe directamente:
   [cyan]> x^2 - 5*x + 6 = 0[/cyan]

[yellow]💡 TIPS:[/yellow]
   • Los menús aceptan números o nombres
   • Escribe "1" o "derivada" en el menú
   • Puedes omitir "= 0" en ecuaciones
   • Usa TAB para autocompletar (si disponible)
        """
        self.console.print(Panel(text, border_style="blue"))
