"""Interfaz de sistemas con prompts completamente limpios"""
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt
from rich.table import Table
from utils.menu_helper import numbered_menu
from systems.linear_system_solver import LinearSystemSolver
from systems.nonlinear_system_solver import NonlinearSystemSolver
from systems.multiple_functions_analyzer import MultipleFunctionsAnalyzer
from systems.trigonometric_system_solver import TrigonometricSystemSolver
import sympy as sp

class SystemsInterface:
    """Interfaz para sistemas con campos de entrada limpios"""
    
    def __init__(self):
        self.console = Console()
        self.linear_solver = LinearSystemSolver()
        self.nonlinear_solver = NonlinearSystemSolver()
        self.multi_analyzer = MultipleFunctionsAnalyzer()
        self.trig_solver = TrigonometricSystemSolver()
    
    def run(self):
        """Menú principal"""
        while True:
            self.console.print("\n[bold cyan]╔════════════════════════════════════════════╗[/bold cyan]")
            self.console.print("[bold cyan]║  🔢 SISTEMAS Y ANÁLISIS MÚLTIPLE           ║[/bold cyan]")
            self.console.print("[bold cyan]╚════════════════════════════════════════════╝[/bold cyan]\n")
            
            self.console.print("[yellow]🔢 SISTEMAS DE ECUACIONES:[/yellow]")
            self.console.print("  • [cyan]2x2-lineal[/cyan]     - Sistema lineal 2×2")
            self.console.print("  • [cyan]3x3-lineal[/cyan]     - Sistema lineal 3×3")
            self.console.print("  • [cyan]2x2-nolineal[/cyan]   - Sistema no lineal 2×2")
            self.console.print("  • [cyan]trigonometrico[/cyan] - Sistema trigonométrico")
            self.console.print("  • [cyan]trig-especial[/cyan]  - Sistemas trigonométricos especiales")
            self.console.print("  • [cyan]grafico[/cyan]        - Análisis gráfico de sistema")
            
            self.console.print("\n[yellow]📊 ANÁLISIS MÚLTIPLE DE FUNCIONES:[/yellow]")
            self.console.print("  • [cyan]2-funciones[/cyan]    - Comparar 2 funciones")
            self.console.print("  • [cyan]3-funciones[/cyan]    - Comparar 3 funciones")
            self.console.print("  • [cyan]intersecciones[/cyan] - Encontrar intersecciones")
            
            self.console.print("\n[yellow]📚 RECURSOS:[/yellow]")
            self.console.print("  • [cyan]ejemplos[/cyan]       - Ver ejemplos")
            self.console.print("  • [cyan]ayuda[/cyan]          - Ayuda completa")
            self.console.print("  • [cyan]atras[/cyan]          - Volver\n")

            option = numbered_menu(
                "¿Qué deseas hacer?",
                ["2x2-lineal", "3x3-lineal", "2x2-nolineal", "trigonometrico", "trig-especial", "grafico",
                 "2-funciones", "3-funciones", "intersecciones",
                 "ejemplos", "ayuda", "atras"],
                default_index=11
            )
            
            if option == "atras":
                break
            elif option == "2x2-lineal":
                self._solve_2x2_linear()
            elif option == "3x3-lineal":
                self._solve_3x3_linear()
            elif option == "2x2-nolineal":
                self._solve_2x2_nonlinear()
            elif option == "trigonometrico":
                self._solve_trigonometric_system()
            elif option == "trig-especial":
                self._solve_special_trigonometric()
            elif option == "grafico":
                self._graphic_analysis()
            elif option == "2-funciones":
                self._analyze_two_functions()
            elif option == "3-funciones":
                self._analyze_three_functions()
            elif option == "intersecciones":
                self._find_function_intersections()
            elif option == "ejemplos":
                self._show_examples()
            elif option == "ayuda":
                self._show_help()
    
    def _solve_2x2_linear(self):
        """Resolver sistema lineal 2×2 - PROMPTS LIMPIOS"""
        self.console.print("\n[bold yellow]═══ SISTEMA LINEAL 2×2 ═══[/bold yellow]\n")
        
        self.console.print("[cyan]Formato:[/cyan] ax + by = c")
        self.console.print("[yellow]💡 Ejemplo:[/yellow] 2*x + 3*y = 7\n")
        
        eq1 = self._get_clean_input("Ecuación 1", "2*x + 3*y = 7")
        eq2 = self._get_clean_input("Ecuación 2", "x - y = 1")
        
        vars_input = self._get_clean_input("Variables (separadas por coma)", "x,y")
        vars_list = [v.strip() for v in vars_input.split(',')]
        
        try:
            result = self.linear_solver.solve_2x2_system(eq1, eq2, vars_list)
            
            self._show_steps(result['steps'])
            
            if result.get('solution'):
                self._show_solution_table(result['solution'], vars_list)
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _solve_3x3_linear(self):
        """Resolver sistema lineal 3×3 - PROMPTS LIMPIOS"""
        self.console.print("\n[bold yellow]═══ SISTEMA LINEAL 3×3 ═══[/bold yellow]\n")
        
        self.console.print("[cyan]Formato:[/cyan] ax + by + cz = d")
        self.console.print("[yellow]💡 Ejemplo:[/yellow] 2*x + y - z = 3\n")
        
        eq1 = self._get_clean_input("Ecuación 1", "2*x + y - z = 3")
        eq2 = self._get_clean_input("Ecuación 2", "x - y + 2*z = 1")
        eq3 = self._get_clean_input("Ecuación 3", "3*x + 2*y + z = 5")
        
        vars_input = self._get_clean_input("Variables (separadas por coma)", "x,y,z")
        vars_list = [v.strip() for v in vars_input.split(',')]
        
        try:
            result = self.linear_solver.solve_3x3_system(eq1, eq2, eq3, vars_list)
            
            self._show_steps(result['steps'])
            
            if result.get('solution'):
                self._show_solution_table(result['solution'], vars_list)
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _solve_2x2_nonlinear(self):
        """Resolver sistema no lineal 2×2 - PROMPTS LIMPIOS"""
        self.console.print("\n[bold yellow]═══ SISTEMA NO LINEAL 2×2 ═══[/bold yellow]\n")

        self.console.print("[yellow]💡 Ejemplos:[/yellow]")
        self.console.print("  [green]x^2 + y^2 = 25[/green] (círculo)")
        self.console.print("  [green]x + y = 7[/green] (línea)\n")

        eq1 = self._get_clean_input("Ecuación 1", "x^2 + y^2 = 25")
        eq2 = self._get_clean_input("Ecuación 2", "x + y = 7")

        vars_input = self._get_clean_input("Variables (separadas por coma)", "x,y")
        vars_list = [v.strip() for v in vars_input.split(',')]

        try:
            result = self.nonlinear_solver.solve_2x2_nonlinear(eq1, eq2, vars_list)

            self._show_steps(result['steps'])

            if result.get('solutions'):
                self.console.print("\n[bold green]✅ SOLUCIONES ENCONTRADAS:[/bold green]")
                for i, sol in enumerate(result['solutions'], 1):
                    if isinstance(sol, dict):
                        x_val = sol.get(list(sol.keys())[0])
                        y_val = sol.get(list(sol.keys())[1])
                    else:
                        x_val, y_val = sol if len(sol) == 2 else (sol[0], "No definido")

                    self.console.print(f"  {i}. {vars_list[0]} = {x_val}, {vars_list[1]} = {y_val}")

            # Ofrecer gráfica
            if numbered_menu("¿Generar gráfica del sistema?", ["si", "no"], default_index=0) == "si":
                filename = self.nonlinear_solver.analyze_system_graphically(eq1, eq2, vars_list)
                if filename:
                    self.console.print(f"\n[bold green]📊 Gráfica generada: {filename}[/bold green]")
                    self.console.print(f"[dim]Para ver: termux-open {filename}[/dim]")

        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _solve_trigonometric_system(self):
        """Resolver sistema trigonométrico - PROMPTS COMPLETAMENTE LIMPIOS"""
        self.console.print("\n[bold yellow]═══ SISTEMA TRIGONOMÉTRICO ═══[/bold yellow]\n")
        
        self.console.print("[cyan]Funciones soportadas:[/cyan] sin(x), cos(x), tan(x)")
        self.console.print("[yellow]💡 Ejemplos:[/yellow]")
        self.console.print("  [green]sin(x) + cos(y) = 1[/green]")
        self.console.print("  [green]sin(x) - cos(y) = 0[/green]\n")
        
        eq1 = self._get_clean_input("Ecuación 1", "sin(x) + cos(y) = 1")
        eq2 = self._get_clean_input("Ecuación 2", "sin(x) - cos(y) = 0")
        
        vars_input = self._get_clean_input("Variables (separadas por coma)", "x,y")
        vars_list = [v.strip() for v in vars_input.split(',')]
        
        try:
            result = self.trig_solver.solve_trigonometric_system(eq1, eq2, vars_list)
            
            self._show_steps(result['steps'])
            
            if result.get('solutions'):
                if len(vars_list) == 1:
                    self._show_single_var_solutions(result['solutions'], vars_list[0])
                else:
                    self._show_trigonometric_solutions(result['solutions'], vars_list)
            
            # Ofrecer gráfica
            if numbered_menu("¿Generar gráfica del sistema?", ["si", "no"], default_index=0) == "si":
                filename = self.trig_solver.plot_trig_system(eq1, eq2, vars_list)
                if filename:
                    self.console.print(f"\n[bold green]📊 Gráfica generada: {filename}[/bold green]")
                    self.console.print(f"[dim]Para ver: termux-open {filename}[/dim]")
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _solve_special_trigonometric(self):
        """Resolver sistemas trigonométricos especiales - PROMPTS LIMPIOS"""
        self.console.print("\n[bold yellow]═══ SISTEMAS TRIGONOMÉTRICOS ESPECIALES ═══[/bold yellow]\n")
        
        self.console.print("[yellow]Tipos disponibles:[/yellow]")
        self.console.print("  • [cyan]sin-cos-lineal[/cyan] - Sistema lineal en sin(x) y cos(x)")
        self.console.print("  • [cyan]suma-angulos[/cyan]   - Sistema con suma y diferencia de ángulos")
        self.console.print("  • [cyan]producto-suma[/cyan]  - Sistema producto-suma")
        self.console.print("  • [cyan]angulo-doble[/cyan]   - Sistema con ángulos dobles\n")

        system_type = numbered_menu(
            "Tipo de sistema",
            ["sin-cos-lineal", "suma-angulos", "producto-suma", "angulo-doble"],
            default_index=0
        )
        
        if system_type == "sin-cos-lineal":
            self._solve_sin_cos_linear_special()
        elif system_type == "suma-angulos":
            self._solve_angle_sum_special()
        else:
            self.console.print("[yellow]⚠️ Tipo aún no implementado[/yellow]")
    
    def _solve_sin_cos_linear_special(self):
        """Sistema especial lineal en sin y cos - PROMPTS LIMPIOS"""
        self.console.print("\n[yellow]Sistema del tipo:[/yellow] a*sin(x) + b*cos(x) = c, d*sin(x) + e*cos(x) = f")
        self.console.print("[yellow]💡 Ejemplo:[/yellow] sin(x) + cos(x) = √2, sin(x) - cos(x) = 0\n")
        
        # Pedir coeficientes con prompts limpios
        a = float(self._get_clean_input("Coeficiente a (de sin(x) en eq1)", "1"))
        b = float(self._get_clean_input("Coeficiente b (de cos(x) en eq1)", "1"))
        c_val = self._get_clean_input("Término independiente c (eq1)", "sqrt(2)")
        
        d = float(self._get_clean_input("Coeficiente d (de sin(x) en eq2)", "1"))
        e = float(self._get_clean_input("Coeficiente e (de cos(x) en eq2)", "-1"))
        f_val = self._get_clean_input("Término independiente f (eq2)", "0")
        
        # Convertir valores
        try:
            c_parsed = sp.sympify(c_val)
            f_parsed = sp.sympify(f_val)
        except:
            c_parsed = float(c_val)
            f_parsed = float(f_val)
        
        params = {
            'eq1_coeffs': [a, b, c_parsed],
            'eq2_coeffs': [d, e, f_parsed]
        }
        
        try:
            result = self.trig_solver.solve_special_trig_systems('sin_cos_linear', **params)
            
            self._show_steps(result['steps'])
            
            if result.get('solutions'):
                self.console.print(f"\n[bold green]✅ Soluciones: {result['solutions']}[/bold green]")
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _solve_angle_sum_special(self):
        """Sistema especial con suma de ángulos - PROMPTS LIMPIOS"""
        self.console.print("\n[yellow]Sistema del tipo:[/yellow] sin(x+y) = a, cos(x-y) = b")
        self.console.print("[yellow]💡 Ejemplo:[/yellow] sin(x+y) = 1/2, cos(x-y) = √3/2\n")
        
        sum_val = self._get_clean_input("Valor de sin(x+y)", "1/2")
        diff_val = self._get_clean_input("Valor de cos(x-y)", "sqrt(3)/2")
        
        try:
            sum_parsed = sp.sympify(sum_val)
            diff_parsed = sp.sympify(diff_val)
        except:
            sum_parsed = float(sum_val)
            diff_parsed = float(diff_val)
        
        params = {
            'sum_value': sum_parsed,
            'diff_value': diff_parsed
        }
        
        try:
            result = self.trig_solver.solve_special_trig_systems('angle_sum', **params)
            
            self._show_steps(result['steps'])
            
            if result.get('solutions'):
                self.console.print(f"\n[bold green]✅ Soluciones: {result['solutions']}[/bold green]")
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _graphic_analysis(self):
        """Análisis gráfico de sistema - PROMPTS LIMPIOS"""
        self.console.print("\n[bold yellow]═══ ANÁLISIS GRÁFICO Y SOLUCIÓN ═══[/bold yellow]\n")

        self.console.print("[yellow]💡 Ejemplos:[/yellow]")
        self.console.print("  [green]x^2 + y^2 = 25[/green] (círculo)")
        self.console.print("  [green]x + y = 7[/green] (línea)\n")

        eq1 = self._get_clean_input("Ecuación 1", "x^2 + y^2 = 25")
        eq2 = self._get_clean_input("Ecuación 2", "x + y = 7")

        vars_input = self._get_clean_input("Variables (separadas por coma)", "x,y")
        vars_list = [v.strip() for v in vars_input.split(',')]

        try:
            # Primero resolver el sistema
            result = self.nonlinear_solver.solve_2x2_nonlinear(eq1, eq2, vars_list)

            self._show_steps(result['steps'])

            if result.get('solutions'):
                self.console.print("\n[bold green]✅ SOLUCIONES ENCONTRADAS:[/bold green]")
                for i, sol in enumerate(result['solutions'], 1):
                    if isinstance(sol, dict):
                        x_val = sol.get(list(sol.keys())[0])
                        y_val = sol.get(list(sol.keys())[1])
                    else:
                        x_val, y_val = sol if len(sol) == 2 else (sol[0], "No definido")

                    self.console.print(f"  {i}. {vars_list[0]} = {x_val}, {vars_list[1]} = {y_val}")

            # Luego generar la gráfica
            self.console.print("\n[cyan]Generando gráfica...[/cyan]")
            filename = self.nonlinear_solver.analyze_system_graphically(eq1, eq2, vars_list)

            if filename:
                self.console.print(f"\n[bold green]📊 Gráfica generada: {filename}[/bold green]")
                self.console.print(f"[dim]Para ver: termux-open {filename}[/dim]")

        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _analyze_two_functions(self):
        """Analizar dos funciones - PROMPTS LIMPIOS"""
        self.console.print("\n[bold yellow]═══ ANÁLISIS DE DOS FUNCIONES ═══[/bold yellow]\n")
        
        self.console.print("[yellow]💡 Ejemplos:[/yellow]")
        self.console.print("  [green]x^2[/green], [green]2*x + 1[/green], [green]sin(x)[/green]\n")
        
        func1 = self._get_clean_input("Función 1 f₁(x) =", "x^2")
        func2 = self._get_clean_input("Función 2 f₂(x) =", "2*x + 1")
        
        try:
            result = self.multi_analyzer.analyze_two_functions(func1, func2)
            
            self._show_steps(result['steps'])
            
            if result.get('graph'):
                self.console.print(f"\n[bold green]📊 Gráfica comparativa: {result['graph']}[/bold green]")
                self.console.print(f"[dim]Para ver: termux-open {result['graph']}[/dim]")
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _analyze_three_functions(self):
        """Analizar tres funciones - PROMPTS LIMPIOS"""
        self.console.print("\n[bold yellow]═══ ANÁLISIS DE TRES FUNCIONES ═══[/bold yellow]\n")
        
        self.console.print("[yellow]💡 Ejemplos:[/yellow]")
        self.console.print("  [green]x^2[/green], [green]2*x + 1[/green], [green]sin(x)[/green]\n")
        
        func1 = self._get_clean_input("Función 1 f₁(x) =", "x^2")
        func2 = self._get_clean_input("Función 2 f₂(x) =", "2*x + 1")
        func3 = self._get_clean_input("Función 3 f₃(x) =", "sin(x)")
        
        try:
            result = self.multi_analyzer.analyze_three_functions(func1, func2, func3)
            
            self._show_steps(result['steps'])
            
            if result.get('graph'):
                self.console.print(f"\n[bold green]📊 Gráfica comparativa: {result['graph']}[/bold green]")
                self.console.print(f"[dim]Para ver: termux-open {result['graph']}[/dim]")
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _find_function_intersections(self):
        """Encontrar intersecciones entre funciones - PROMPTS LIMPIOS"""
        self.console.print("\n[bold yellow]═══ INTERSECCIONES ENTRE FUNCIONES ═══[/bold yellow]\n")
        
        self.console.print("[yellow]💡 Ejemplos:[/yellow]")
        self.console.print("  [green]x^2[/green] y [green]2*x + 1[/green]\n")
        
        func1 = self._get_clean_input("Función 1 f₁(x) =", "x^2")
        func2 = self._get_clean_input("Función 2 f₂(x) =", "2*x + 1")
        
        try:
            # Usar el analizador para encontrar intersecciones
            result = self.multi_analyzer.analyze_two_functions(func1, func2)
            
            if result.get('intersections'):
                self.console.print("\n[bold green]🎯 INTERSECCIONES ENCONTRADAS:[/bold green]")
                for i, (x_val, y_val) in enumerate(result['intersections'], 1):
                    self.console.print(f"  {i}. Punto: ({x_val}, {y_val})")
            else:
                self.console.print("\n[yellow]⚠️ No se encontraron intersecciones[/yellow]")
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _get_clean_input(self, prompt_text, example_value):
        """Obtiene entrada limpia del usuario - SIN DEFAULT VISIBLE"""
        while True:
            user_input = Prompt.ask(f"[cyan]{prompt_text}[/cyan]")
            
            # Si está vacío, ofrecer usar el ejemplo
            if not user_input.strip():
                use_example = Prompt.ask(
                    f"[yellow]¿Usar el ejemplo '{example_value}'?[/yellow]",
                    choices=["s", "n"],
                    default="s"
                )
                if use_example.lower() == 's':
                    return example_value
                else:
                    self.console.print("[red]Por favor ingresa un valor válido[/red]")
                    continue
            else:
                return user_input.strip()
    
    def _show_steps(self, steps):
        """Mostrar pasos"""
        self.console.print(f"\n[bold green]═══ PASOS DE RESOLUCIÓN ═══[/bold green]\n")
        
        for i, step in enumerate(steps, 1):
            self.console.print(f"[bold cyan]Paso {i}: {step['title']}[/bold cyan]")
            panel = Panel(f"[green]{step['content']}[/green]", border_style="blue")
            self.console.print(panel)
            self.console.print(f"[yellow]💡 {step['explanation']}[/yellow]\n")
    
    def _show_solution_table(self, solution, vars_list):
        """Mostrar solución en tabla"""
        table = Table(title="📊 Solución del Sistema")
        table.add_column("Variable", style="cyan")
        table.add_column("Valor", style="green")
        
        if isinstance(solution, dict):
            for var in vars_list:
                var_symbol = sp.Symbol(var)
                if var_symbol in solution:
                    table.add_row(var, str(solution[var_symbol]))
        
        self.console.print(table)
    
    def _show_trigonometric_solutions(self, solutions, vars_list):
        """Mostrar soluciones trigonométricas"""
        if not solutions:
            return
        
        self.console.print("\n[bold green]✅ SOLUCIONES TRIGONOMÉTRICAS:[/bold green]")
        
        if isinstance(solutions, dict):
            solutions = [solutions]
        
        for i, sol in enumerate(solutions[:8], 1):  # Mostrar máximo 8 soluciones
            if isinstance(sol, dict):
                x_val = sol.get(sp.Symbol(vars_list[0]), 'No definido')
                y_val = sol.get(sp.Symbol(vars_list[1]), 'No definido') if len(vars_list) > 1 else None
                
                if y_val is not None:
                    self.console.print(f"  {i}. {vars_list[0]} = {x_val}, {vars_list[1]} = {y_val}")
                else:
                    self.console.print(f"  {i}. {vars_list[0]} = {x_val}")
            else:
                self.console.print(f"  {i}. {sol}")
        
        if len(solutions) > 8:
            self.console.print(f"  ... y {len(solutions) - 8} soluciones más")
        
        self.console.print("\n[dim]Nota: Las funciones trigonométricas tienen soluciones periódicas[/dim]")
    

    def _show_single_var_solutions(self, solutions, var):
        """Mostrar soluciones de una variable"""
        if not solutions:
            return
        
        self.console.print("\n[bold green]✅ SOLUCIONES TRIGONOMÉTRICAS:[/bold green]")
        
        for i, sol in enumerate(solutions[:10], 1):  # Mostrar máximo 10 soluciones
            try:
                # Convertir a decimal para mejor legibilidad
                if hasattr(sol, 'evalf'):
                    decimal_val = float(sol.evalf())
                    self.console.print(f"  {i}. {var} = {sol} ≈ {decimal_val:.6f}")
                else:
                    self.console.print(f"  {i}. {var} = {sol}")
            except:
                self.console.print(f"  {i}. {var} = {sol}")
        
        if len(solutions) > 10:
            self.console.print(f"  ... y {len(solutions) - 10} soluciones más")
        
        self.console.print("\n[dim]Nota: Las funciones trigonométricas tienen soluciones periódicas[/dim]")

    def _show_examples(self):
        """Mostrar ejemplos"""
        examples = """
[bold cyan]📖 EJEMPLOS DE SISTEMAS Y ANÁLISIS MÚLTIPLE[/bold cyan]

[yellow]Sistemas Lineales 2×2:[/yellow]
  • 2x + 3y = 7, x - y = 1
  • Solución: x = 2.8, y = 0.4

[yellow]Sistemas Lineales 3×3:[/yellow]
  • 2x + y - z = 3
  • x - y + 2z = 1  
  • 3x + 2y + z = 5

[yellow]Sistemas No Lineales:[/yellow]
  • x² + y² = 25 (círculo)
  • x + y = 7 (línea)
  • Intersecciones: puntos donde se cruzan

[yellow]Sistemas Trigonométricos:[/yellow]
  • sin(x) + cos(y) = 1, sin(x) - cos(y) = 0
  • sin(x+y) = 1/2, cos(x-y) = √3/2
  • 2*sin(x)*cos(x) = 1, sin²(x) + cos²(x) = 1

[yellow]Análisis de Múltiples Funciones:[/yellow]
  • f₁(x) = x², f₂(x) = 2x + 1
  • Intersecciones, comparación de propiedades
  • Gráficas comparativas

[yellow]Casos Especiales:[/yellow]
  • Sistemas sin solución (inconsistentes)
  • Sistemas con infinitas soluciones
  • Funciones que no se intersectan
        """
        self.console.print(Panel(examples, border_style="blue"))
    
    def _show_help(self):
        """Mostrar ayuda"""
        help_text = """
[bold cyan]🆘 AYUDA - SISTEMAS Y ANÁLISIS MÚLTIPLE[/bold cyan]

[yellow]Sistemas de Ecuaciones:[/yellow]
  • [cyan]2x2-lineal[/cyan]: Sistemas de 2 ecuaciones lineales con 2 variables
  • [cyan]3x3-lineal[/cyan]: Sistemas de 3 ecuaciones lineales con 3 variables  
  • [cyan]2x2-nolineal[/cyan]: Sistemas con ecuaciones cuadráticas, círculos, etc.
  • [cyan]trigonometrico[/cyan]: Sistemas con sin, cos, tan
  • [cyan]trig-especial[/cyan]: Sistemas trigonométricos especiales
  • [cyan]grafico[/cyan]: Visualización gráfica de las soluciones

[yellow]Análisis de Múltiples Funciones:[/yellow]
  • [cyan]2-funciones[/cyan]: Compara 2 funciones, encuentra intersecciones
  • [cyan]3-funciones[/cyan]: Análisis simultáneo de 3 funciones
  • [cyan]intersecciones[/cyan]: Encuentra puntos de cruce específicos

[yellow]Sistemas Trigonométricos:[/yellow]
  • Lineales en sin/cos: a*sin(x) + b*cos(x) = c
  • Suma de ángulos: sin(x+y), cos(x-y)
  • Identidades trigonométricas aplicadas automáticamente
  • Soluciones periódicas consideradas

[yellow]Formatos Soportados:[/yellow]
  • Lineales: 2*x + 3*y = 7
  • Cuadráticas: x^2 + y^2 = 25
  • Trigonométricas: sin(x) + cos(y) = 1
  • Funciones: x^2, sin(x), log(x), etc.

[yellow]Métodos de Solución:[/yellow]
  • Eliminación de Gauss
  • Métodos matriciales
  • Métodos numéricos (sistemas no lineales)
  • Métodos trigonométricos especializados
  • Análisis gráfico
        """
        self.console.print(Panel(help_text, border_style="green"))
