"""Conecta resolución de ecuaciones con análisis de funciones"""
from functions.function_analyzer import FunctionAnalyzer
from rich.console import Console
from rich.prompt import Confirm

class EquationFunctionConnector:
    """Conecta ecuaciones resueltas con análisis de funciones"""
    
    def __init__(self):
        self.analyzer = FunctionAnalyzer()
        self.console = Console()
    
    def offer_function_analysis(self, equation_str, solutions):
        """Ofrece analizar la función relacionada después de resolver ecuación"""
        
        # Extraer la parte izquierda de la ecuación (la función)
        if '=' in equation_str:
            left_side = equation_str.split('=')[0].strip()
        else:
            left_side = equation_str.strip()
        
        self.console.print(f"\n[yellow]💡 ¿Te gustaría ver el análisis de la función f(x) = {left_side}?[/yellow]")
        self.console.print("[yellow]   (gráfica, dominio, rango, vértice, etc.)[/yellow]")
        
        if Confirm.ask("[cyan]¿Analizar función?[/cyan]", default=True):
            try:
                self.console.print(f"\n[bold cyan]📊 ANÁLISIS DE LA FUNCIÓN f(x) = {left_side}[/bold cyan]")
                
                result = self.analyzer.analyze_function(left_side)
                
                # Mostrar análisis
                self.console.print(f"\n[bold green]═══ ANÁLISIS PASO A PASO ═══[/bold green]\n")
                
                for i, step in enumerate(result['steps'], 1):
                    self.console.print(f"[bold cyan]Paso {i}: {step['title']}[/bold cyan]")
                    self.console.print(f"[green]{step['content']}[/green]")
                    self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")
                
                # Mostrar gráfica si se generó
                if result['graph']:
                    self.console.print(f"[bold green]📊 Gráfica generada: {result['graph']}[/bold green]")
                    self.console.print(f"[dim]Para ver: termux-open {result['graph']}[/dim]\n")
                
                # Conectar soluciones con gráfica
                if solutions:
                    self.console.print(f"[bold yellow]🎯 CONEXIÓN ECUACIÓN-FUNCIÓN:[/bold yellow]")
                    self.console.print(f"• Las soluciones x = {solutions} son los puntos donde f(x) = 0")
                    self.console.print(f"• En la gráfica aparecen como intersecciones con el eje x")
                    self.console.print(f"• La función f(x) = {left_side} describe la parábola/curva completa")
                    
            except Exception as e:
                self.console.print(f"[red]❌ Error al analizar función: {e}[/red]")
