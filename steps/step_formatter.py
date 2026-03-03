"""Formateador de pasos"""
from rich.console import Console
from rich.panel import Panel

class StepFormatter:
    def __init__(self):
        self.console = Console()
    
    def print_steps(self, steps: list):
        self.console.print("\n[bold magenta]═══ 📝 PASOS ═══[/bold magenta]\n")
        
        for i, step in enumerate(steps, 1):
            self.console.print(f"[bold cyan]Paso {i}: {step['description']}[/bold cyan]")
            panel = Panel(f"[green]{step['content']}[/green]", border_style="blue", padding=(0, 2))
            self.console.print(panel)
            
            if step.get('explanation'):
                self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]")
            self.console.print()
