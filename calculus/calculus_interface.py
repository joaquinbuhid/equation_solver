"""Interfaz de cálculo mejorada"""
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from typing import Optional
import re
from utils.logger import logger
from utils.menu_helper import numbered_menu

class CalculusInterface:
    """Interfaz para cálculo"""

    def __init__(self):
        self.console = Console()

        # Importar solvers con manejo específico de excepciones
        try:
            from calculus.derivative_solver import DerivativeSolver
            self.derivative_solver = DerivativeSolver()
            self.has_derivative = True
            logger.info("DerivativeSolver cargado correctamente")
        except ImportError as e:
            logger.error(f"No se pudo importar DerivativeSolver: {e}")
            self.has_derivative = False
        except Exception as e:
            logger.error(f"Error al inicializar DerivativeSolver: {e}")
            self.has_derivative = False

        try:
            from calculus.integral_solver import IntegralSolver
            self.integral_solver = IntegralSolver()
            self.has_integral = True
            logger.info("IntegralSolver cargado correctamente")
        except ImportError as e:
            logger.error(f"No se pudo importar IntegralSolver: {e}")
            self.has_integral = False
        except Exception as e:
            logger.error(f"Error al inicializar IntegralSolver: {e}")
            self.has_integral = False

        try:
            from calculus.limit_solver import LimitSolver
            self.limit_solver = LimitSolver()
            self.has_limit = True
            logger.info("LimitSolver cargado correctamente")
        except ImportError as e:
            logger.error(f"No se pudo importar LimitSolver: {e}")
            self.has_limit = False
        except Exception as e:
            logger.error(f"Error al inicializar LimitSolver: {e}")
            self.has_limit = False

        try:
            from steps.step_formatter import StepFormatter
            self.formatter: Optional[StepFormatter] = StepFormatter()
            logger.info("StepFormatter cargado correctamente")
        except ImportError as e:
            logger.error(f"No se pudo importar StepFormatter: {e}")
            self.formatter = None
        except Exception as e:
            logger.error(f"Error al inicializar StepFormatter: {e}")
            self.formatter = None
    
    def run(self):
        """Menú de cálculo"""
        while True:
            self.console.print("\n[bold cyan]═══════════════════════════════════════[/bold cyan]")
            self.console.print("[bold cyan]  📐 CÁLCULO DIFERENCIAL E INTEGRAL   [/bold cyan]")
            self.console.print("[bold cyan]═══════════════════════════════════════[/bold cyan]\n")
            
            options = []
            
            self.console.print("[yellow]Opciones:[/yellow]")
            
            if self.has_derivative:
                options.append("derivada")
                self.console.print("  • [cyan]derivada[/cyan] - Calcular derivadas")
            
            if self.has_integral:
                options.append("integral")
                self.console.print("  • [cyan]integral[/cyan] - Calcular integrales")
            
            if self.has_limit:
                options.append("limite")
                self.console.print("  • [cyan]limite[/cyan]   - Calcular límites")
            
            options.extend(["ejemplos", "atras"])
            self.console.print("  • [cyan]ejemplos[/cyan] - Ver ejemplos")
            self.console.print("  • [cyan]atras[/cyan]    - Volver\n")

            try:
                option = numbered_menu(
                    "Opción",
                    options,
                    default_index=len(options)-1
                )
            except (KeyboardInterrupt, EOFError):
                logger.info("Usuario interrumpió el menú de cálculo")
                break
            except Exception as e:
                logger.error(f"Error al obtener opción del usuario: {e}")
                break
            
            if option == "atras":
                break
            elif option == "derivada":
                self.calc_derivative()
            elif option == "integral":
                self.calc_integral()
            elif option == "limite":
                self.calc_limit()
            elif option == "ejemplos":
                self.show_examples()
    
    def calc_limit(self):
        """Calcular límite"""
        if not self.has_limit:
            self.console.print("[red]❌ Módulo de límites no disponible[/red]")
            return
        
        self.console.print("\n[bold yellow]═══════════════════════════════════════[/bold yellow]")
        self.console.print("[bold yellow]        ∞ CALCULAR LÍMITE ∞            [/bold yellow]")
        self.console.print("[bold yellow]═══════════════════════════════════════[/bold yellow]\n")
        
        self.console.print("[cyan]Ejemplos de funciones:[/cyan]")
        self.console.print("  [green](x^2 - 1)/(x - 1)[/green]")
        self.console.print("  [green]sin(x)/x[/green]")
        self.console.print("  [green]1/x[/green]")
        self.console.print("  [green](2*x^2 + 1)/(x^2 - 3)[/green]\n")
        
        self.console.print("[yellow]⚠️  Escribe solo la función, SIN 'lim' ni flechas[/yellow]\n")
        
        func = Prompt.ask("[bold cyan]Función f(x)[/bold cyan]")
        
        # Detectar si escribió lim(...)
        func = self._extract_function_from_limit(func)
        
        var = Prompt.ask("[cyan]Variable[/cyan]", default="x")
        
        self.console.print("\n[cyan]Punto donde calcular el límite:[/cyan]")
        self.console.print("  • Número: [green]0[/green], [green]1[/green], [green]2[/green], etc.")
        self.console.print("  • Infinito: [green]inf[/green] o [green]-inf[/green]\n")
        
        point = Prompt.ask("[bold cyan]Punto[/bold cyan]", default="0")
        
        # Lateral?
        if point.lower() not in ['inf', '-inf', 'infinito', '-infinito', 'infinity', '-infinity']:
            self.console.print("\n[cyan]Tipo de límite:[/cyan]")
            self.console.print("  • [green]bilateral[/green] - Por ambos lados")
            self.console.print("  • [green]derecha[/green]   - Solo x → a⁺")
            self.console.print("  • [green]izquierda[/green] - Solo x → a⁻\n")
            
            tipo = Prompt.ask(
                "[cyan]Tipo[/cyan]",
                choices=["bilateral", "derecha", "izquierda"],
                default="bilateral"
            )
            direction = '+' if tipo == "derecha" else '-' if tipo == "izquierda" else None
        else:
            direction = None
        
        try:
            result = self.limit_solver.solve(func, var, point, direction)
            
            # Mostrar pasos
            self.console.print("\n[bold green]═══ SOLUCIÓN PASO A PASO ═══[/bold green]\n")
            
            if self.formatter:
                self.formatter.print_steps(result['steps'])
            else:
                for step in result['steps']:
                    self.console.print(f"[bold cyan]{step['title']}[/bold cyan]")
                    panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
                    self.console.print(panel)
                    self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")
            
            # Resultado final
            self.console.print(f"[bold green]{'='*50}[/bold green]")
            self.console.print(f"[bold green]        ✅ RESULTADO DEL LÍMITE        [/bold green]")
            self.console.print(f"[bold green]{'='*50}[/bold green]\n")
            
            point_text = '∞' if str(result['point']) == 'oo' else '-∞' if str(result['point']) == '-oo' else str(result['point'])
            dir_symbol = '⁺' if direction == '+' else '⁻' if direction == '-' else ''
            
            self.console.print(f"   lim(x→{point_text}{dir_symbol}) {result['original']} = [bold green]{result['limit']}[/bold green]\n")
            
            # Mostrar gráfica
            if result.get('graph'):
                import os
                graph_path = os.path.abspath(result['graph'])
                self.console.print(f"[bold blue]📊 Gráfica guardada:[/bold blue]")
                self.console.print(f"   [cyan]{graph_path}[/cyan]\n")
            
        except Exception as e:
            self.console.print(f"\n[red]❌ Error: {e}[/red]")
            self.console.print("[yellow]💡 Verifica que la función esté bien escrita[/yellow]")
            self.console.print("[yellow]💡 Usa * para multiplicar (ej: 2*x, no 2x)[/yellow]")
    
    def _extract_function_from_limit(self, text):
        """Extrae la función si el usuario escribió lim(...)"""
        # Si escribió algo como "lim(x→0) sin(x)/x"
        # Intentar extraer solo "sin(x)/x"
        
        # Buscar patrones como lim(x→...) función
        pattern1 = r'lim\s*\([^)]+\)\s+(.+)'
        match = re.search(pattern1, text, re.IGNORECASE)
        if match:
            self.console.print(f"[yellow]💡 Detecté que escribiste el límite completo[/yellow]")
            self.console.print(f"[yellow]💡 Extraje la función: {match.group(1)}[/yellow]\n")
            return match.group(1).strip()
        
        # Buscar patrones como lim función when x→...
        pattern2 = r'lim\s+(.+?)\s+when|as|where'
        match = re.search(pattern2, text, re.IGNORECASE)
        if match:
            return match.group(1).strip()
        
        # Si no encontró patrones, devolver como está
        return text
    
    def calc_derivative(self):
        """Calcular derivada"""
        if not self.has_derivative:
            self.console.print("[red]❌ No disponible[/red]")
            return
        
        self.console.print("\n[bold yellow]═══════════════════════════════════════[/bold yellow]")
        self.console.print("[bold yellow]        📊 CALCULAR DERIVADA           [/bold yellow]")
        self.console.print("[bold yellow]═══════════════════════════════════════[/bold yellow]\n")
        
        self.console.print("[cyan]Ejemplos:[/cyan]")
        self.console.print("  [green]x^3 - 2*x^2 + 5*x[/green]")
        self.console.print("  [green]sin(x)*cos(x)[/green]")
        self.console.print("  [green]exp(x^2)[/green]\n")
        
        func = Prompt.ask("[bold cyan]Función f(x)[/bold cyan]")
        var = Prompt.ask("[cyan]Variable[/cyan]", default="x")
        order = int(Prompt.ask("[cyan]Orden (1=primera, 2=segunda...)[/cyan]", default="1"))
        
        point = None
        if Confirm.ask("\n[yellow]¿Evaluar en un punto específico?[/yellow]", default=False):
            try:
                point = float(Prompt.ask("[cyan]Punto[/cyan]"))
            except (ValueError, TypeError) as e:
                logger.warning(f"Punto inválido ingresado: {e}. Usando punto=None")
                point = None
        
        try:
            result = self.derivative_solver.solve(func, var, order, point)
            
            self.console.print("\n[bold green]═══ SOLUCIÓN PASO A PASO ═══[/bold green]\n")
            
            if self.formatter:
                self.formatter.print_steps(result['steps'])
            else:
                for step in result['steps']:
                    self.console.print(f"[bold cyan]{step['title']}[/bold cyan]")
                    panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
                    self.console.print(panel)
                    self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")
            
            self.console.print(f"\n[bold green]{'='*50}[/bold green]")
            self.console.print(f"[bold green]✅ f{'′'*order}({var}) = {result['derivative']}[/bold green]")
            self.console.print(f"[bold green]{'='*50}[/bold green]\n")
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def calc_integral(self):
        """Calcular integral"""
        if not self.has_integral:
            self.console.print("[red]❌ No disponible[/red]")
            return
        
        self.console.print("\n[bold yellow]═══════════════════════════════════════[/bold yellow]")
        self.console.print("[bold yellow]        ∫ CALCULAR INTEGRAL            [/bold yellow]")
        self.console.print("[bold yellow]═══════════════════════════════════════[/bold yellow]\n")
        
        tipo = Prompt.ask(
            "[cyan]Tipo de integral[/cyan]",
            choices=["indefinida", "definida", "atras"],
            default="indefinida"
        )
        
        if tipo == "atras":
            return
        
        self.console.print("\n[cyan]Ejemplos:[/cyan]")
        self.console.print("  [green]x^2[/green]")
        self.console.print("  [green]sin(x)[/green]")
        self.console.print("  [green]1/x[/green]\n")
        
        func = Prompt.ask("[bold cyan]Función f(x)[/bold cyan]")
        var = Prompt.ask("[cyan]Variable[/cyan]", default="x")
        
        try:
            if tipo == "indefinida":
                result = self.integral_solver.solve_indefinite(func, var)
                
                self.console.print("\n[bold green]═══ SOLUCIÓN PASO A PASO ═══[/bold green]\n")
                
                if self.formatter:
                    self.formatter.print_steps(result['steps'])
                else:
                    for step in result['steps']:
                        self.console.print(f"[bold cyan]{step['title']}[/bold cyan]")
                        panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
                        self.console.print(panel)
                        self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")
                
                self.console.print(f"\n[bold green]{'='*50}[/bold green]")
                self.console.print(f"[bold green]✅ ∫ {result['original']} d{var} = {result['integral']} + C[/bold green]")
                self.console.print(f"[bold green]{'='*50}[/bold green]\n")
                
                # Mostrar gráfica
                if result.get('graph'):
                    import os
                    graph_path = os.path.abspath(result['graph'])
                    self.console.print(f"[bold blue]📊 Gráfica guardada:[/bold blue]")
                    self.console.print(f"   [cyan]{graph_path}[/cyan]")
                    self.console.print(f"\n[dim]Abre con: termux-open {result['graph']}[/dim]\n")
            
            else:  # definida
                lower = Prompt.ask("[cyan]Límite inferior[/cyan]", default="0")
                upper = Prompt.ask("[cyan]Límite superior[/cyan]", default="1")
                
                result = self.integral_solver.solve_definite(func, var, lower, upper)
                
                self.console.print("\n[bold green]═══ SOLUCIÓN PASO A PASO ═══[/bold green]\n")
                
                if self.formatter:
                    self.formatter.print_steps(result['steps'])
                else:
                    for step in result['steps']:
                        self.console.print(f"[bold cyan]{step['title']}[/bold cyan]")
                        panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
                        self.console.print(panel)
                        self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")
                
                self.console.print(f"\n[bold green]{'='*50}[/bold green]")
                self.console.print(f"[bold green]✅ ∫[{result['limits'][0]}→{result['limits'][1]}] = {result['result']}[/bold green]")
                if result['numeric']:
                    self.console.print(f"[bold green]   ≈ {result['numeric']:.6f}[/bold green]")
                self.console.print(f"[bold green]{'='*50}[/bold green]\n")
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def show_examples(self):
        """Ejemplos"""
        ex = """
[bold cyan]📖 EJEMPLOS DE CÁLCULO[/bold cyan]

[bold yellow]═══ LÍMITES ═══[/bold yellow]

[cyan]Forma indeterminada 0/0:[/cyan]
  Función: [green](x^2 - 1)/(x - 1)[/green]
  Punto: [green]1[/green]
  Resultado: [green]2[/green]

[cyan]Límite trigonométrico:[/cyan]
  Función: [green]sin(x)/x[/green]
  Punto: [green]0[/green]
  Resultado: [green]1[/green] (límite notable)

[cyan]Límite al infinito:[/cyan]
  Función: [green](2*x^2 + 1)/(x^2 - 3)[/green]
  Punto: [green]inf[/green]
  Resultado: [green]2[/green]

[cyan]Límite lateral:[/cyan]
  Función: [green]1/x[/green]
  Punto: [green]0[/green]
  Tipo: [green]derecha[/green]
  Resultado: [green]+∞[/green]

[bold yellow]═══ DERIVADAS ═══[/bold yellow]

  • x^3 - 2*x^2 + 5*x  →  3x² - 4x + 5
  • sin(x)*cos(x)      →  cos²(x) - sin²(x)
  • exp(x^2)           →  2x·exp(x²)

[bold yellow]═══ INTEGRALES ═══[/bold yellow]

  • ∫ x^2 dx           →  x³/3 + C
  • ∫ sin(x) dx        →  -cos(x) + C
  • ∫[0→π] sin(x) dx   →  2

[dim]Nota: Usa * para multiplicar (2*x, no 2x)[/dim]
        """
        self.console.print(Panel(ex, border_style="blue", title="📚 Ejemplos"))
