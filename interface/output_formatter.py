"""OutputFormatter arreglado para compatibilidad universal"""
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Confirm
import sympy as sp

class OutputFormatter:
    """Formateador de salida compatible con todas las estructuras"""
    
    def __init__(self):
        self.console = Console()
    
    def display_result(self, result, equation_type):
        """Muestra resultados de ecuaciones con manejo robusto de errores"""
        try:
            # Mostrar pasos si existen
            if 'steps' in result and result['steps']:
                self._display_steps(result['steps'])
            
            # Mostrar soluciones
            if 'solutions' in result:
                self._display_solutions(result['solutions'], equation_type)
            
            # Mostrar información adicional si existe
            if 'additional_info' in result:
                self._display_additional_info(result['additional_info'])
            
            # Mostrar gráfica si existe
            if 'graph' in result and result['graph']:
                self._display_graph_info(result['graph'])
                
        except Exception as e:
            self.console.print(f"[red]❌ Error al mostrar resultado: {e}[/red]")
            # Mostrar información básica como fallback
            if 'solutions' in result:
                self.console.print(f"[green]✅ Soluciones encontradas: {result['solutions']}[/green]")
    
    def _display_steps(self, steps):
        """Muestra pasos con manejo robusto de diferentes formatos"""
        self.console.print(f"\n[bold green]═══ 📝 PASOS ═══[/bold green]\n")
        
        for i, step in enumerate(steps, 1):
            try:
                # Extraer título
                title = self._get_step_value(step, ['title', 'step_title', 'name'], f"Paso {i}")
                
                # Extraer contenido
                content = self._get_step_value(step, ['content', 'equation', 'result', 'value'], "")
                
                # Extraer descripción/explicación
                description = self._get_step_value(step, ['description', 'explanation', 'note'], "")
                
                # Mostrar paso
                self.console.print(f"[bold cyan]Paso {i}: {title}[/bold cyan]")
                
                if content:
                    panel = Panel(f"[green]{content}[/green]", border_style="blue")
                    self.console.print(panel)
                
                if description:
                    self.console.print(f"[yellow]💡 {description}[/yellow]")
                
                self.console.print()
                
            except Exception as e:
                # Si hay error con un paso específico, continuar con los demás
                self.console.print(f"[dim]Paso {i}: [error al mostrar][/dim]\n")
                continue
    
    def _get_step_value(self, step, keys, default=""):
        """Extrae valor de paso usando múltiples claves posibles"""
        if isinstance(step, dict):
            for key in keys:
                if key in step and step[key] is not None:
                    return str(step[key])
        return default
    
    def _display_solutions(self, solutions, equation_type):
        """Muestra soluciones"""
        if not solutions:
            self.console.print("[bold red]❌ Sin soluciones[/bold red]")
            return
        
        self.console.print("[bold green]✅ SOLUCIONES:[/bold green]")
        
        for i, sol in enumerate(solutions, 1):
            try:
                # Convertir solución a formato legible
                if hasattr(sol, 'evalf'):
                    # Es una expresión de SymPy
                    numeric_val = float(sol.evalf())
                    self.console.print(f"  {i}. x = {sol} ≈ {numeric_val:.6f}")
                else:
                    # Es un número simple
                    self.console.print(f"  {i}. x = {sol}")
            except:
                # Si no se puede convertir, mostrar como string
                self.console.print(f"  {i}. x = {sol}")
    
    def _display_additional_info(self, info):
        """Muestra información adicional"""
        if info:
            self.console.print(f"\n[cyan]ℹ️  {info}[/cyan]")
    
    def _display_graph_info(self, graph_file):
        """Muestra información de gráfica"""
        self.console.print(f"\n[bold blue]📊 Gráfica guardada:[/bold blue] {graph_file}")
        self.console.print(f"[dim]Abre el archivo PNG para ver la gráfica[/dim]")
    
    def format_number(self, num, precision=6):
        """Formatea números de manera legible"""
        try:
            if hasattr(num, 'evalf'):
                return f"{float(num.evalf()):.{precision}f}"
            else:
                return f"{float(num):.{precision}f}"
        except:
            return str(num)
    
    def display_verification(self, original_eq, solutions):
        """Muestra verificación de soluciones"""
        if not solutions:
            return
        
        self.console.print(f"\n[bold cyan]🔍 VERIFICACIÓN:[/bold cyan]")
        
        for i, sol in enumerate(solutions, 1):
            try:
                # Sustituir solución en ecuación original
                x = sp.Symbol('x')
                eq_left = original_eq.lhs if hasattr(original_eq, 'lhs') else original_eq
                
                result = eq_left.subs(x, sol)
                result_val = float(result.evalf()) if hasattr(result, 'evalf') else result
                
                if abs(result_val) < 1e-10:  # Prácticamente cero
                    self.console.print(f"  ✅ x = {sol}: {result_val:.10f} ≈ 0")
                else:
                    self.console.print(f"  ⚠️  x = {sol}: {result_val:.10f}")
                    
            except Exception as e:
                self.console.print(f"  ❓ x = {sol}: No se pudo verificar")
