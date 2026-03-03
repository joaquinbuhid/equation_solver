"""Interfaz del módulo de trigonometría"""
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table
from utils.menu_helper import numbered_menu
from trigonometry.trig_calculator import TrigCalculator
from trigonometry.identity_verifier import IdentityVerifier
from trigonometry.trig_simplifier import TrigSimplifier
from trigonometry.trig_advanced import AdvancedTrigCalculator
import numpy as np

class TrigInterface:
    """Interfaz para el módulo de trigonometría"""

    def __init__(self):
        self.console = Console()
        self.calculator = TrigCalculator()
        self.verifier = IdentityVerifier()
        self.simplifier = TrigSimplifier()
        self.advanced = AdvancedTrigCalculator()
    
    def run(self):
        """Menú principal de trigonometría"""
        while True:
            self.console.print("\n[bold cyan]╔═══════════════════════════════════════╗[/bold cyan]")
            self.console.print("[bold cyan]║  📐 MÓDULO DE TRIGONOMETRÍA          ║[/bold cyan]")
            self.console.print("[bold cyan]╚═══════════════════════════════════════╝[/bold cyan]\n")

            self.console.print("[yellow]🔵 FUNCIONES BÁSICAS:[/yellow]")
            self.console.print("  • [cyan]calcular[/cyan]     - sin, cos, tan, cot, sec, csc")
            self.console.print("  • [cyan]inversas[/cyan]     - arcsin, arccos, arctan, etc.")

            self.console.print("\n[yellow]🌊 FUNCIONES HIPERBÓLICAS:[/yellow]")
            self.console.print("  • [cyan]hiperbolica[/cyan]  - sinh, cosh, tanh, coth, sech, csch")
            self.console.print("  • [cyan]inv-hiper[/cyan]    - arsinh, arcosh, artanh")

            self.console.print("\n[yellow]🔍 IDENTIDADES Y SIMPLIFICACIÓN:[/yellow]")
            self.console.print("  • [cyan]identidad[/cyan]    - Verificar identidades")
            self.console.print("  • [cyan]simplificar[/cyan]  - Simplificar expresiones")
            self.console.print("  • [cyan]identidades[/cyan]  - Ver todas las identidades")
            self.console.print("  • [cyan]id-hiper[/cyan]     - Identidades hiperbólicas")

            self.console.print("\n[yellow]📊 TABLAS Y REFERENCIAS:[/yellow]")
            self.console.print("  • [cyan]tabla[/cyan]        - Tabla de valores notables")

            self.console.print("\n[yellow]📚 CONTROL:[/yellow]")
            self.console.print("  • [cyan]atras[/cyan]        - Volver\n")

            option = numbered_menu(
                "¿Qué deseas hacer?",
                ["calcular", "inversas", "hiperbolica", "inv-hiper",
                 "identidad", "simplificar", "identidades", "id-hiper",
                 "tabla", "atras"],
                default_index=9
            )

            if option == "atras":
                break
            elif option == "calcular":
                self._calculate()
            elif option == "inversas":
                self._calculate_inverse()
            elif option == "hiperbolica":
                self._calculate_hyperbolic()
            elif option == "inv-hiper":
                self._calculate_inverse_hyperbolic()
            elif option == "identidad":
                self._verify_identity()
            elif option == "simplificar":
                self._simplify()
            elif option == "tabla":
                self._show_table()
            elif option == "identidades":
                self._show_identities()
            elif option == "id-hiper":
                self._show_hyperbolic_identities()
    
    def _calculate(self):
        """Calcular valor trigonométrico"""
        self.console.print("\n[bold yellow]═══ CALCULADORA TRIGONOMÉTRICA ═══[/bold yellow]\n")
        
        function = Prompt.ask(
            "[cyan]Función[/cyan]",
            choices=["sin", "cos", "tan", "cot", "sec", "csc"],
            default="sin"
        )
        
        angle = float(Prompt.ask("[cyan]Ángulo[/cyan]", default="30"))
        
        unit = Prompt.ask(
            "[cyan]Unidad[/cyan]",
            choices=["degrees", "radians"],
            default="degrees"
        )
        
        result = self.calculator.calculate(function, angle, unit)
        
        # Mostrar pasos
        self.console.print(f"\n[bold green]═══ SOLUCIÓN PASO A PASO ═══[/bold green]\n")
        
        for i, step in enumerate(result['steps'], 1):
            self.console.print(f"[bold cyan]Paso {i}: {step['title']}[/bold cyan]")
            panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
            self.console.print(panel)
            self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")
        
        # Resultado final
        self.console.print(f"[bold green]{'='*50}[/bold green]")
        if result.get('exact'):
            self.console.print(f"[bold green]✅ {function}({angle}{'' if unit == 'radians' else '°'}) = {result['exact']}[/bold green]")
            if result['numeric'] != np.inf:
                self.console.print(f"[bold green]   ≈ {result['numeric']:.6f}[/bold green]")
        else:
            self.console.print(f"[bold green]✅ {function}({angle}{'' if unit == 'radians' else '°'}) = {result['numeric']:.6f}[/bold green]")
        self.console.print(f"[bold green]{'='*50}[/bold green]\n")
    
    def _verify_identity(self):
        """Verificar identidad"""
        self.console.print("\n[bold yellow]═══ VERIFICADOR DE IDENTIDADES ═══[/bold yellow]\n")
        
        self.console.print("[yellow]Ejemplos:[/yellow]")
        self.console.print("  [green]sin(x)**2 + cos(x)**2  =  1[/green]")
        self.console.print("  [green]tan(x)  =  sin(x)/cos(x)[/green]\n")
        
        left = Prompt.ask("[cyan]Lado izquierdo[/cyan]")
        right = Prompt.ask("[cyan]Lado derecho[/cyan]")
        
        result = self.verifier.verify(left, right)
        
        # Mostrar pasos
        self.console.print(f"\n[bold green]═══ VERIFICACIÓN PASO A PASO ═══[/bold green]\n")
        
        for i, step in enumerate(result['steps'], 1):
            self.console.print(f"[bold cyan]Paso {i}: {step['title']}[/bold cyan]")
            panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
            self.console.print(panel)
            self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")
        
        # Resultado
        if result['is_identity']:
            self.console.print(f"[bold green]{'='*50}[/bold green]")
            self.console.print(f"[bold green]✅ IDENTIDAD VERDADERA[/bold green]")
            self.console.print(f"[bold green]{result['left']} = {result['right']}[/bold green]")
            self.console.print(f"[bold green]{'='*50}[/bold green]\n")
        else:
            self.console.print(f"[bold red]{'='*50}[/bold red]")
            self.console.print(f"[bold red]❌ NO ES UNA IDENTIDAD[/bold red]")
            self.console.print(f"[bold red]{result['left']} ≠ {result['right']}[/bold red]")
            self.console.print(f"[bold red]{'='*50}[/bold red]\n")
    
    def _simplify(self):
        """Simplificar expresión"""
        self.console.print("\n[bold yellow]═══ SIMPLIFICADOR TRIGONOMÉTRICO ═══[/bold yellow]\n")
        
        self.console.print("[yellow]Ejemplos:[/yellow]")
        self.console.print("  [green]sin(x)*cos(x)/tan(x)[/green]")
        self.console.print("  [green]sin(x)**2/(1-cos(x)**2)[/green]\n")
        
        expression = Prompt.ask("[cyan]Expresión[/cyan]")
        
        result = self.simplifier.simplify(expression)
        
        # Mostrar pasos
        self.console.print(f"\n[bold green]═══ SIMPLIFICACIÓN PASO A PASO ═══[/bold green]\n")
        
        for i, step in enumerate(result['steps'], 1):
            self.console.print(f"[bold cyan]Paso {i}: {step['title']}[/bold cyan]")
            panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
            self.console.print(panel)
            self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")
        
        # Resultado
        self.console.print(f"[bold green]{'='*50}[/bold green]")
        self.console.print(f"[bold green]✅ {result['original']} = {result['final']}[/bold green]")
        self.console.print(f"[bold green]{'='*50}[/bold green]\n")
    
    def _show_table(self):
        """Mostrar tabla de valores notables"""
        self.console.print("\n[bold cyan]📊 TABLA DE VALORES NOTABLES[/bold cyan]\n")
        
        table = Table(title="Ángulos notables")
        table.add_column("Ángulo", style="cyan", justify="center")
        table.add_column("Radianes", style="yellow", justify="center")
        table.add_column("sin", style="green", justify="center")
        table.add_column("cos", style="green", justify="center")
        table.add_column("tan", style="green", justify="center")
        
        angles = [
            (0, "0", "0", "1", "0"),
            (30, "π/6", "1/2", "√3/2", "√3/3"),
            (45, "π/4", "√2/2", "√2/2", "1"),
            (60, "π/3", "√3/2", "1/2", "√3"),
            (90, "π/2", "1", "0", "∞"),
        ]
        
        for angle_deg, angle_rad, sin_val, cos_val, tan_val in angles:
            table.add_row(f"{angle_deg}°", angle_rad, sin_val, cos_val, tan_val)
        
        self.console.print(table)
        self.console.print()
    
    def _show_identities(self):
        """Mostrar identidades comunes"""
        identities = self.verifier.show_common_identities()

        self.console.print("\n[bold cyan]📚 IDENTIDADES TRIGONOMÉTRICAS COMUNES[/bold cyan]\n")

        for category, identity_list in identities.items():
            self.console.print(f"[bold yellow]{category}:[/bold yellow]")
            for identity in identity_list:
                self.console.print(f"  • [green]{identity}[/green]")
            self.console.print()

    def _calculate_inverse(self):
        """Calcular función trigonométrica inversa"""
        self.console.print("\n[bold yellow]═══ FUNCIONES INVERSAS ═══[/bold yellow]\n")

        function = Prompt.ask(
            "[cyan]Función[/cyan]",
            choices=["arcsin", "arccos", "arctan", "arccot", "arcsec", "arccsc"],
            default="arcsin"
        )

        self.console.print("\n[yellow]💡 Recuerda los dominios:[/yellow]")
        if function in ["arcsin", "arccos"]:
            self.console.print("[yellow]  arcsin, arccos: valor debe estar en [-1, 1][/yellow]")
        elif function in ["arcsec", "arccsc"]:
            self.console.print("[yellow]  arcsec, arccsc: |valor| debe ser ≥ 1[/yellow]")
        else:
            self.console.print("[yellow]  arctan, arccot: cualquier valor real[/yellow]")

        value = float(Prompt.ask("\n[cyan]Valor[/cyan]", default="0.5"))

        try:
            result = self.advanced.calculate_inverse_trig(function, value)

            # Mostrar pasos
            self.console.print(f"\n[bold green]═══ SOLUCIÓN PASO A PASO ═══[/bold green]\n")

            for i, step in enumerate(result['steps'], 1):
                self.console.print(f"[bold cyan]Paso {i}: {step['title']}[/bold cyan]")
                panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
                self.console.print(panel)
                self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")

            # Resultado final
            self.console.print(f"[bold green]{'='*50}[/bold green]")
            self.console.print(f"[bold green]✅ {function}({value}) = {result['result_deg']:.2f}° = {result['result_rad']:.6f} rad[/bold green]")
            self.console.print(f"[bold green]{'='*50}[/bold green]\n")

        except ValueError as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")

    def _calculate_hyperbolic(self):
        """Calcular función hiperbólica"""
        self.console.print("\n[bold yellow]═══ FUNCIONES HIPERBÓLICAS ═══[/bold yellow]\n")

        function = Prompt.ask(
            "[cyan]Función[/cyan]",
            choices=["sinh", "cosh", "tanh", "coth", "sech", "csch"],
            default="sinh"
        )

        x = Prompt.ask("[cyan]Valor de x[/cyan]", default="1")

        try:
            result = self.advanced.calculate_hyperbolic(function, x)

            # Mostrar pasos
            self.console.print(f"\n[bold green]═══ SOLUCIÓN PASO A PASO ═══[/bold green]\n")

            for i, step in enumerate(result['steps'], 1):
                self.console.print(f"[bold cyan]Paso {i}: {step['title']}[/bold cyan]")
                panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
                self.console.print(panel)
                self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")

            # Resultado final
            self.console.print(f"[bold green]{'='*50}[/bold green]")
            self.console.print(f"[bold green]✅ {function}({x}) = {result['value']:.6f}[/bold green]")
            self.console.print(f"[bold green]{'='*50}[/bold green]\n")

        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")

    def _calculate_inverse_hyperbolic(self):
        """Calcular función hiperbólica inversa"""
        self.console.print("\n[bold yellow]═══ FUNCIONES HIPERBÓLICAS INVERSAS ═══[/bold yellow]\n")

        function = Prompt.ask(
            "[cyan]Función[/cyan]",
            choices=["arsinh", "arcosh", "artanh"],
            default="arsinh"
        )

        self.console.print("\n[yellow]💡 Recuerda los dominios:[/yellow]")
        if function == "arcosh":
            self.console.print("[yellow]  arcosh: valor debe ser ≥ 1[/yellow]")
        elif function == "artanh":
            self.console.print("[yellow]  artanh: |valor| debe ser < 1[/yellow]")
        else:
            self.console.print("[yellow]  arsinh: cualquier valor real[/yellow]")

        value = Prompt.ask("\n[cyan]Valor[/cyan]", default="1")

        try:
            result = self.advanced.calculate_inverse_hyperbolic(function, value)

            # Mostrar pasos
            self.console.print(f"\n[bold green]═══ SOLUCIÓN PASO A PASO ═══[/bold green]\n")

            for i, step in enumerate(result['steps'], 1):
                self.console.print(f"[bold cyan]Paso {i}: {step['title']}[/bold cyan]")
                panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
                self.console.print(panel)
                self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")

            # Resultado final
            self.console.print(f"[bold green]{'='*50}[/bold green]")
            self.console.print(f"[bold green]✅ {function}({value}) = {result['result']:.6f}[/bold green]")
            self.console.print(f"[bold green]{'='*50}[/bold green]\n")

        except ValueError as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")

    def _show_hyperbolic_identities(self):
        """Mostrar identidades hiperbólicas"""
        identities = self.advanced.show_hyperbolic_identities()

        self.console.print("\n[bold cyan]📚 IDENTIDADES HIPERBÓLICAS[/bold cyan]\n")

        for category, identity_list in identities.items():
            self.console.print(f"[bold yellow]{category}:[/bold yellow]")
            for identity in identity_list:
                self.console.print(f"  • [green]{identity}[/green]")
            self.console.print()
