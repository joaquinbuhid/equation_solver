"""Interfaz con prompts limpios - sin función pre-rellenada"""
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table
from utils.menu_helper import numbered_menu
from functions.exponential_calculator import ExponentialCalculator
from functions.logarithmic_calculator import LogarithmicCalculator
from functions.function_analyzer import FunctionAnalyzer

class FunctionsInterface:
    """Interfaz con entrada limpia para funciones"""
    
    def __init__(self):
        self.console = Console()
        self.exp_calc = ExponentialCalculator()
        self.log_calc = LogarithmicCalculator()
        self.analyzer = FunctionAnalyzer()
    
    def run(self):
        """Menú principal"""
        while True:
            self.console.print("\n[bold cyan]╔═══════════════════════════════════════╗[/bold cyan]")
            self.console.print("[bold cyan]║  📈 ANÁLISIS COMPLETO DE FUNCIONES   ║[/bold cyan]")
            self.console.print("[bold cyan]╚═══════════════════════════════════════╝[/bold cyan]\n")
            
            self.console.print("[yellow]🔍 ANALIZAR FUNCIONES:[/yellow]")
            self.console.print("  • [cyan]lineal[/cyan]        - f(x) = mx + b")
            self.console.print("  • [cyan]cuadratica[/cyan]    - f(x) = ax² + bx + c")
            self.console.print("  • [cyan]cubica[/cyan]        - f(x) = ax³ + bx² + cx + d")
            self.console.print("  • [cyan]polinomial[/cyan]    - f(x) = anxⁿ + ... + a₁x + a₀")
            self.console.print("  • [cyan]trigonometrica[/cyan] - f(x) = sin(x), cos(x), tan(x)...")
            self.console.print("  • [cyan]exponencial[/cyan]   - f(x) = aˣ")
            self.console.print("  • [cyan]logaritmica[/cyan]   - f(x) = log_a(x)")
            self.console.print("  • [cyan]racional[/cyan]      - f(x) = P(x)/Q(x)")
            self.console.print("  • [cyan]personalizada[/cyan] - Cualquier función")
            
            self.console.print("\n[yellow]⚡ CALCULADORAS ESPECÍFICAS:[/yellow]")
            self.console.print("  • [cyan]calc-exp[/cyan]      - Calcular aˣ")
            self.console.print("  • [cyan]calc-log[/cyan]      - Calcular log_a(x)")
            self.console.print("  • [cyan]ecuacion-exp[/cyan]  - Resolver aˣ = b")
            self.console.print("  • [cyan]ecuacion-log[/cyan]  - Resolver log_a(x) = b")
            
            self.console.print("\n[yellow]📚 RECURSOS:[/yellow]")
            self.console.print("  • [cyan]propiedades[/cyan]   - Ver propiedades por tipo")
            self.console.print("  • [cyan]ejemplos[/cyan]      - Ver ejemplos")
            self.console.print("  • [cyan]atras[/cyan]         - Volver\n")

            option = numbered_menu(
                "¿Qué deseas hacer?",
                ["lineal", "cuadratica", "cubica", "polinomial", "trigonometrica",
                 "exponencial", "logaritmica", "racional", "personalizada",
                 "calc-exp", "calc-log", "ecuacion-exp", "ecuacion-log",
                 "propiedades", "ejemplos", "atras"],
                default_index=15
            )
            
            if option == "atras":
                break
            elif option in ["lineal", "cuadratica", "cubica", "polinomial", "trigonometrica", 
                           "exponencial", "logaritmica", "racional", "personalizada"]:
                self._analyze_function_type(option)
            elif option == "calc-exp":
                self._calculate_exponential()
            elif option == "calc-log":
                self._calculate_logarithmic()
            elif option == "ecuacion-exp":
                self._solve_exponential_equation()
            elif option == "ecuacion-log":
                self._solve_logarithmic_equation()
            elif option == "propiedades":
                self._show_properties()
            elif option == "ejemplos":
                self._show_examples()
    
    def _analyze_function_type(self, func_type):
        """Analiza función de tipo específico - CON PROMPT LIMPIO"""
        
        # Mapeo de tipos a información
        function_info = {
            'lineal': {
                'title': 'FUNCIÓN LINEAL',
                'form': 'f(x) = mx + b',
                'example': '2*x + 3',
                'description': 'Línea recta con pendiente constante'
            },
            'cuadratica': {
                'title': 'FUNCIÓN CUADRÁTICA',
                'form': 'f(x) = ax² + bx + c',
                'example': 'x^2 - 4*x + 3',
                'description': 'Parábola con vértice y eje de simetría'
            },
            'cubica': {
                'title': 'FUNCIÓN CÚBICA',
                'form': 'f(x) = ax³ + bx² + cx + d',
                'example': 'x^3 - 2*x^2 + x - 1',
                'description': 'Curva con hasta 2 puntos críticos'
            },
            'polinomial': {
                'title': 'FUNCIÓN POLINOMIAL',
                'form': 'f(x) = anxⁿ + ... + a₁x + a₀',
                'example': 'x^4 - 5*x^2 + 4',
                'description': 'Polinomio de grado mayor a 3'
            },
            'trigonometrica': {
                'title': 'FUNCIÓN TRIGONOMÉTRICA',
                'form': 'f(x) = sin(x), cos(x), tan(x)...',
                'example': 'sin(x) + cos(x)',
                'description': 'Función periódica y oscilatoria'
            },
            'exponencial': {
                'title': 'FUNCIÓN EXPONENCIAL',
                'form': 'f(x) = aˣ',
                'example': '2^x',
                'description': 'Crecimiento/decrecimiento exponencial'
            },
            'logaritmica': {
                'title': 'FUNCIÓN LOGARÍTMICA',
                'form': 'f(x) = log_a(x)',
                'example': 'log(x)',
                'description': 'Crecimiento/decrecimiento logarítmico'
            },
            'racional': {
                'title': 'FUNCIÓN RACIONAL',
                'form': 'f(x) = P(x)/Q(x)',
                'example': '(x^2 - 1)/(x + 1)',
                'description': 'Cociente de polinomios'
            },
            'personalizada': {
                'title': 'FUNCIÓN PERSONALIZADA',
                'form': 'f(x) = cualquier expresión',
                'example': 'sqrt(x) + exp(x)',
                'description': 'Cualquier función que definas'
            }
        }
        
        info = function_info[func_type]
        
        # Mostrar información clara
        self.console.print(f"\n[bold yellow]═══ {info['title']} ═══[/bold yellow]\n")
        
        self.console.print(f"[cyan]Forma general:[/cyan] {info['form']}")
        self.console.print(f"[cyan]Descripción:[/cyan] {info['description']}")
        self.console.print(f"[yellow]💡 Ejemplo:[/yellow] f(x) = {info['example']}\n")
        
        # NUEVO: Pedir función SIN valor por defecto
        while True:
            function_expr = Prompt.ask("[bold green]Ingresa tu función f(x) =[/bold green]")
            
            # Si está vacío, sugerir el ejemplo
            if not function_expr.strip():
                use_example = Prompt.ask(
                    f"[yellow]¿Usar el ejemplo f(x) = {info['example']}?[/yellow]",
                    choices=["s", "n"],
                    default="s"
                )
                if use_example.lower() == 's':
                    function_expr = info['example']
                    break
                else:
                    self.console.print("[red]Por favor ingresa una función válida[/red]")
                    continue
            else:
                break
        
        try:
            # Analizar función
            self.console.print(f"\n[cyan]🔍 Analizando f(x) = {function_expr}...[/cyan]\n")
            
            result = self.analyzer.analyze_function(function_expr, func_type)
            
            # Mostrar análisis paso a paso
            self._show_analysis_steps(result['steps'])
            
            # Mostrar resumen
            self._show_analysis_summary(result)
            
            # Mostrar gráfica si se generó
            if result['graph']:
                self.console.print(f"\n[bold green]📊 Gráfica generada:[/bold green]")
                self.console.print(f"   [cyan]{result['graph']}[/cyan]")
                self.console.print(f"[dim]Para ver: termux-open {result['graph']}[/dim]\n")
            
        except Exception as e:
            self.console.print(f"[red]❌ Error al analizar función: {e}[/red]")
    
    def _calculate_exponential(self):
        """Calcular función exponencial"""
        self.console.print("\n[bold yellow]═══ CALCULADORA EXPONENCIAL ═══[/bold yellow]\n")
        
        base = Prompt.ask(
            "[cyan]Base (a)[/cyan]",
            choices=["e", "2", "10", "otro"],
            default="e"
        )
        
        if base == "otro":
            base = Prompt.ask("[cyan]Ingresa la base[/cyan]")
        
        exponent = Prompt.ask("[cyan]Exponente (x)[/cyan]", default="1")
        
        result = self.exp_calc.calculate(base, exponent)
        self._show_steps(result['steps'])
        
        # Resultado final
        self.console.print(f"[bold green]✅ {base}^({exponent}) = {result['result_symbolic']}[/bold green]")
        if result['result_numeric']:
            self.console.print(f"[bold green]   ≈ {result['result_numeric']:.6f}[/bold green]")
    
    def _calculate_logarithmic(self):
        """Calcular función logarítmica"""
        self.console.print("\n[bold yellow]═══ CALCULADORA LOGARÍTMICA ═══[/bold yellow]\n")
        
        base = Prompt.ask(
            "[cyan]Base del logaritmo[/cyan]",
            choices=["e", "2", "10", "otro"],
            default="e"
        )
        
        if base == "otro":
            base = Prompt.ask("[cyan]Ingresa la base[/cyan]")
        
        argument = Prompt.ask("[cyan]Argumento (x)[/cyan]", default="1")
        
        result = self.log_calc.calculate(base, argument)
        
        if 'error' in result:
            self.console.print(f"[red]❌ Error: {result['error']}[/red]")
            return
        
        self._show_steps(result['steps'])
        
        log_name = 'ln' if base == 'e' else f'log_{base}'
        self.console.print(f"[bold green]✅ {log_name}({argument}) = {result['result_symbolic']}[/bold green]")
        if result['result_numeric']:
            self.console.print(f"[bold green]   ≈ {result['result_numeric']:.6f}[/bold green]")
    
    def _solve_exponential_equation(self):
        """Resolver ecuación exponencial"""
        self.console.print("\n[bold yellow]═══ ECUACIÓN EXPONENCIAL ═══[/bold yellow]\n")
        
        self.console.print("[yellow]Ejemplos:[/yellow]")
        self.console.print("  [green]2^x = 8[/green]")
        self.console.print("  [green]e^x = 5[/green]\n")
        
        equation = Prompt.ask("[cyan]Ecuación[/cyan]")
        
        result = self.exp_calc.solve_equation(equation)
        self._show_steps(result['steps'])
        
        if result['solutions']:
            solutions_str = [str(sol) for sol in result['solutions']]
            self.console.print(f"[bold green]✅ Soluciones: x = {', '.join(solutions_str)}[/bold green]")
        else:
            self.console.print(f"[bold red]❌ Sin soluciones[/bold red]")
    
    def _solve_logarithmic_equation(self):
        """Resolver ecuación logarítmica"""
        self.console.print("\n[bold yellow]═══ ECUACIÓN LOGARÍTMICA ═══[/bold yellow]\n")
        
        self.console.print("[yellow]Ejemplos:[/yellow]")
        self.console.print("  [green]log(x) = 2[/green]")
        self.console.print("  [green]ln(x) = 1[/green]\n")
        
        equation = Prompt.ask("[cyan]Ecuación[/cyan]")
        
        result = self.log_calc.solve_equation(equation)
        self._show_steps(result['steps'])
        
        if result['solutions']:
            solutions_str = [str(sol) for sol in result['solutions']]
            self.console.print(f"[bold green]✅ Soluciones: x = {', '.join(solutions_str)}[/bold green]")
        else:
            self.console.print(f"[bold red]❌ Sin soluciones válidas[/bold red]")
    
    def _show_analysis_steps(self, steps):
        """Muestra pasos del análisis"""
        self.console.print(f"[bold green]═══ ANÁLISIS PASO A PASO ═══[/bold green]\n")
        
        for i, step in enumerate(steps, 1):
            self.console.print(f"[bold cyan]Paso {i}: {step['title']}[/bold cyan]")
            panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
            self.console.print(panel)
            self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")
    
    def _show_analysis_summary(self, result):
        """Muestra resumen del análisis"""
        analysis = result['analysis']
        
        table = Table(title="📊 Resumen del Análisis")
        table.add_column("Propiedad", style="cyan")
        table.add_column("Valor", style="green")
        
        # Propiedades básicas
        if 'domain' in analysis:
            table.add_row("Dominio", str(analysis['domain']))
        if 'range' in analysis:
            table.add_row("Rango", str(analysis['range']))
        if 'y_intercept' in analysis and analysis['y_intercept'] is not None:
            table.add_row("Intersección y", f"(0, {analysis['y_intercept']})")
        if 'vertex' in analysis:
            vertex = analysis['vertex']
            table.add_row("Vértice", f"({vertex[0]}, {vertex[1]})")
        if 'slope' in analysis:
            table.add_row("Pendiente", str(analysis['slope']))
        if 'critical_points' in analysis and analysis['critical_points']:
            critical_str = ", ".join(str(pt) for pt in analysis['critical_points'])
            table.add_row("Puntos críticos", critical_str)
        
        self.console.print(table)
        self.console.print()
    
    def _show_steps(self, steps):
        """Muestra pasos"""
        for i, step in enumerate(steps, 1):
            self.console.print(f"[bold cyan]Paso {i}: {step['title']}[/bold cyan]")
            panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
            self.console.print(panel)
            self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")
    
    def _show_properties(self):
        """Mostrar propiedades de todas las funciones"""
        self.console.print("\n[bold cyan]📚 PROPIEDADES DE FUNCIONES[/bold cyan]\n")
        
        properties = {
            "Funciones Lineales": [
                "f(x) = mx + b",
                "Dominio: ℝ",
                "Rango: ℝ", 
                "Gráfica: línea recta",
                "Pendiente constante: m"
            ],
            "Funciones Cuadráticas": [
                "f(x) = ax² + bx + c",
                "Dominio: ℝ",
                "Gráfica: parábola",
                "Vértice: (-b/2a, f(-b/2a))",
                "Eje de simetría: x = -b/2a"
            ],
            "Funciones Cúbicas": [
                "f(x) = ax³ + bx² + cx + d",
                "Dominio: ℝ",
                "Rango: ℝ",
                "Hasta 2 puntos críticos",
                "Hasta 1 punto de inflexión"
            ],
            "Funciones Trigonométricas": [
                "sin(x), cos(x): Dominio ℝ, Rango [-1,1]",
                "tan(x): Dominio ℝ - {π/2 + nπ}",
                "Periódicas",
                "Oscilatorias"
            ],
            "Funciones Exponenciales": [
                "f(x) = aˣ (a > 0, a ≠ 1)",
                "Dominio: ℝ",
                "Rango: (0, +∞)",
                "Crecimiento/decrecimiento exponencial",
                "Asíntota horizontal: y = 0"
            ],
            "Funciones Logarítmicas": [
                "f(x) = log_a(x) (a > 0, a ≠ 1)",
                "Dominio: (0, +∞)",
                "Rango: ℝ",
                "Crecimiento/decrecimiento logarítmico",
                "Asíntota vertical: x = 0"
            ],
            "Funciones Racionales": [
                "f(x) = P(x)/Q(x)",
                "Dominio: ℝ - {ceros de Q(x)}",
                "Asíntotas verticales en ceros del denominador",
                "Posibles asíntotas horizontales u oblicuas"
            ]
        }
        
        for category, props in properties.items():
            self.console.print(f"[bold yellow]{category}:[/bold yellow]")
            for prop in props:
                self.console.print(f"  • [green]{prop}[/green]")
            self.console.print()
    
    def _show_examples(self):
        """Mostrar ejemplos completos"""
        examples = """
[bold cyan]📖 EJEMPLOS DE TODAS LAS FUNCIONES[/bold cyan]

[yellow]Funciones Lineales:[/yellow]
  • f(x) = 2x + 3 → Pendiente: 2, Intersección y: (0,3)
  • f(x) = -x + 5 → Decreciente, corta y en (0,5)

[yellow]Funciones Cuadráticas:[/yellow]
  • f(x) = x² - 4x + 3 → Vértice: (2,-1), Raíces: x=1,3
  • f(x) = -2x² + 8x → Vértice: (2,8), Abre hacia abajo

[yellow]Funciones Cúbicas:[/yellow]
  • f(x) = x³ - 3x² + 2 → Puntos críticos: x=0,2
  • f(x) = -x³ + 6x² - 9x → Máximos y mínimos locales

[yellow]Funciones Trigonométricas:[/yellow]
  • f(x) = sin(x) → Oscila entre -1 y 1
  • f(x) = 2cos(x) + 1 → Amplitud 2, desplazada hacia arriba

[yellow]Funciones Exponenciales:[/yellow]
  • f(x) = 2ˣ → Crece exponencialmente
  • f(x) = (1/2)ˣ → Decrece exponencialmente

[yellow]Funciones Logarítmicas:[/yellow]
  • f(x) = log(x) → Crece lentamente, x > 0
  • f(x) = ln(x) + 2 → Logaritmo natural desplazado

[yellow]Funciones Racionales:[/yellow]
  • f(x) = 1/x → Hipérbola, asíntotas en x=0, y=0
  • f(x) = (x²-1)/(x+1) → Simplifica a x-1 (x≠-1)
        """
        self.console.print(Panel(examples, border_style="blue"))
