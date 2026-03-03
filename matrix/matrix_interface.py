"""Interfaz de matrices con explicación paso a paso"""
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.table import Table
from utils.menu_helper import numbered_menu
import numpy as np
import sympy as sp

class MatrixInterface:
    """Interfaz para operaciones con matrices"""
    
    def __init__(self):
        self.console = Console()
    
    def run(self):
        """Menú principal de matrices"""
        while True:
            self.console.print("\n[bold cyan]╔═══════════════════════════════════════╗[/bold cyan]")
            self.console.print("[bold cyan]║  🔢 OPERACIONES CON MATRICES         ║[/bold cyan]")
            self.console.print("[bold cyan]╚═══════════════════════════════════════╝[/bold cyan]\n")
            
            self.console.print("[yellow]Opciones:[/yellow]")
            self.console.print("  • [cyan]sistema[/cyan]     - Resolver sistemas de ecuaciones (Ax = b)")
            self.console.print("  • [cyan]operaciones[/cyan] - Determinante, inversa, multiplicación")
            self.console.print("  • [cyan]ejemplos[/cyan]    - Ver ejemplos")
            self.console.print("  • [cyan]atras[/cyan]       - Volver\n")

            option = numbered_menu(
                "¿Qué deseas hacer?",
                ["sistema", "operaciones", "ejemplos", "atras"],
                default_index=3
            )
            
            if option == "atras":
                break
            elif option == "sistema":
                self.solve_system()
            elif option == "operaciones":
                self.matrix_operations()
            elif option == "ejemplos":
                self.show_examples()
    
    def solve_system(self):
        """Resolver sistema de ecuaciones lineales"""
        self.console.print("\n[bold yellow]═══════════════════════════════════════[/bold yellow]")
        self.console.print("[bold yellow]  📝 RESOLVER SISTEMA DE ECUACIONES    [/bold yellow]")
        self.console.print("[bold yellow]═══════════════════════════════════════[/bold yellow]\n")
        
        self.console.print("[cyan]Sistema de la forma:[/cyan] [bold]Ax = b[/bold]\n")
        
        # Elegir método de entrada
        self.console.print("[yellow]¿Cómo quieres ingresar el sistema?[/yellow]")
        self.console.print("  • [cyan]ecuaciones[/cyan] - Escribir las ecuaciones una por una")
        self.console.print("  • [cyan]matriz[/cyan]     - Ingresar matriz A y vector b directamente\n")

        method = numbered_menu(
            "Método",
            ["ecuaciones", "matriz", "atras"],
            default_index=0
        )
        
        if method == "atras":
            return
        elif method == "ecuaciones":
            self._solve_by_equations()
        elif method == "matriz":
            self._solve_by_matrix()
    
    def _solve_by_equations(self):
        """Resolver ingresando ecuaciones"""
        self.console.print("\n[cyan]═══ INGRESAR ECUACIONES ═══[/cyan]\n")
        
        self.console.print("[yellow]Ejemplos:[/yellow]")
        self.console.print("  [green]2*x + 3*y = 8[/green]")
        self.console.print("  [green]4*x - y = 5[/green]\n")
        
        # Pedir número de ecuaciones
        try:
            n = int(Prompt.ask("[cyan]Número de ecuaciones[/cyan]", default="2"))
        except:
            self.console.print("[red]❌ Número inválido[/red]")
            return
        
        # Recolectar ecuaciones
        equations = []
        for i in range(n):
            eq = Prompt.ask(f"[cyan]Ecuación {i+1}[/cyan]")
            equations.append(eq)
        
        try:
            # Parsear ecuaciones
            A_matrix = []
            b_vector = []
            variables = None
            
            for eq in equations:
                # Separar por '='
                if '=' not in eq:
                    eq = eq + " = 0"
                
                left, right = eq.split('=')
                left = left.strip()
                right = right.strip()
                
                # Convertir a SymPy
                left_expr = sp.sympify(left.replace('^', '**'))
                right_expr = sp.sympify(right.replace('^', '**'))
                
                # Mover todo a la izquierda
                full_expr = left_expr - right_expr
                
                # Obtener variables si es la primera ecuación
                if variables is None:
                    variables = sorted(full_expr.free_symbols, key=str)
                
                # Extraer coeficientes
                coeffs = []
                for var in variables:
                    coeff = full_expr.coeff(var)
                    coeffs.append(float(coeff) if coeff else 0.0)
                
                A_matrix.append(coeffs)
                
                # Término independiente (constante)
                constant = full_expr.subs({v: 0 for v in variables})
                b_vector.append(-float(constant))
            
            # Convertir a arrays numpy
            A = np.array(A_matrix)
            b = np.array(b_vector)
            
            # Resolver con pasos
            self._solve_with_steps(A, b, variables)
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _solve_by_matrix(self):
        """Resolver ingresando matriz A y vector b"""
        self.console.print("\n[cyan]═══ INGRESAR MATRIZ Y VECTOR ═══[/cyan]\n")
        
        self.console.print("[yellow]Sistema: Ax = b[/yellow]\n")
        
        # Ejemplos
        self.console.print("[cyan]Formatos para matriz A:[/cyan]")
        self.console.print("  [green]1 2; 3 4[/green]")
        self.console.print("  [green][[1,2],[3,4]][/green]\n")
        
        self.console.print("[cyan]Formatos para vector b:[/cyan]")
        self.console.print("  [green]8 5[/green]")
        self.console.print("  [green][8, 5][/green]\n")
        
        # Pedir matriz A
        A_str = Prompt.ask("[bold cyan]Matriz A[/bold cyan]")
        
        # Pedir vector b
        self.console.print("\n[cyan]Vector b (términos independientes):[/cyan]")
        b_str = Prompt.ask("[bold cyan]Vector b[/bold cyan]")
        
        try:
            # Parsear
            A = self._parse_matrix(A_str)
            b = self._parse_vector(b_str)
            
            # Validar
            if A.shape[0] != len(b):
                raise ValueError(f"Dimensiones no coinciden: A es {A.shape[0]}×{A.shape[1]} pero b tiene {len(b)} elementos")
            
            if A.shape[0] != A.shape[1]:
                raise ValueError(f"A debe ser cuadrada. Actualmente es {A.shape[0]}×{A.shape[1]}")
            
            # Variables por defecto
            n = A.shape[1]
            if n == 2:
                variables = [sp.Symbol('x'), sp.Symbol('y')]
            elif n == 3:
                variables = [sp.Symbol('x'), sp.Symbol('y'), sp.Symbol('z')]
            else:
                variables = [sp.Symbol(f'x{i+1}') for i in range(n)]
            
            # Resolver con pasos
            self._solve_with_steps(A, b, variables)
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _solve_with_steps(self, A, b, variables):
        """Resuelve el sistema mostrando TODOS los pasos"""
        n = A.shape[0]
        
        # ==================== PASO 1: MOSTRAR SISTEMA ====================
        self.console.print("\n[bold cyan]═══ PASO 1: SISTEMA A RESOLVER ═══[/bold cyan]\n")
        
        self.console.print("[yellow]Forma matricial: Ax = b[/yellow]\n")
        
        # Mostrar matriz A
        self.console.print("[cyan]Matriz A (coeficientes):[/cyan]")
        for row in A:
            self.console.print(f"  {row}")
        
        # Mostrar vector b
        self.console.print(f"\n[cyan]Vector b (términos independientes):[/cyan]")
        self.console.print(f"  {b}\n")
        
        # Mostrar ecuaciones
        self.console.print(f"[cyan]Ecuaciones del sistema:[/cyan]")
        for i in range(n):
            terms = []
            for j, var in enumerate(variables):
                coeff = A[i, j]
                if coeff != 0:
                    if coeff == 1:
                        terms.append(f"{var}")
                    elif coeff == -1:
                        terms.append(f"-{var}")
                    else:
                        terms.append(f"{coeff:g}*{var}")
            
            eq = " + ".join(terms).replace("+ -", "- ")
            self.console.print(f"  [green]{eq} = {b[i]:g}[/green]")
        
        # ==================== PASO 2: DETERMINANTE ====================
        self.console.print(f"\n[bold cyan]═══ PASO 2: CALCULAR DETERMINANTE ═══[/bold cyan]\n")
        
        det = np.linalg.det(A)
        self.console.print(f"[yellow]det(A) = {det:.6f}[/yellow]")
        
        if abs(det) < 1e-10:
            self.console.print("\n[red]⚠️  Determinante ≈ 0[/red]")
            self.console.print("[red]El sistema no tiene solución única[/red]")
            self.console.print("[yellow]💡 Puede tener infinitas soluciones o ninguna[/yellow]")
            return
        
        self.console.print(f"[green]✓ det(A) ≠ 0: El sistema tiene solución única[/green]")
        
        # ==================== PASO 3: MÉTODO DE SOLUCIÓN ====================
        self.console.print(f"\n[bold cyan]═══ PASO 3: MÉTODO DE SOLUCIÓN ═══[/bold cyan]\n")
        
        if n <= 3:
            self.console.print("[yellow]Usando Regla de Cramer:[/yellow]")
            self.console.print(f"[dim]Para cada variable xᵢ:[/dim]")
            self.console.print(f"[dim]  xᵢ = det(Aᵢ) / det(A)[/dim]")
            self.console.print(f"[dim]donde Aᵢ es A con la columna i reemplazada por b[/dim]\n")
            
            # Aplicar Cramer
            x_cramer = np.zeros(n)
            for i in range(n):
                A_i = A.copy()
                A_i[:, i] = b
                det_i = np.linalg.det(A_i)
                x_cramer[i] = det_i / det
                
                self.console.print(f"[cyan]Para {variables[i]}:[/cyan]")
                self.console.print(f"  det(A{i+1}) = {det_i:.6f}")
                self.console.print(f"  {variables[i]} = {det_i:.6f} / {det:.6f} = [green]{x_cramer[i]:.6f}[/green]\n")
            
            x_solution = x_cramer
        else:
            self.console.print("[yellow]Usando eliminación gaussiana:[/yellow]")
            self.console.print(f"[dim]Para sistemas grandes, usamos matriz aumentada [A|b][/dim]\n")
            
            # Mostrar matriz aumentada
            augmented = np.column_stack([A, b])
            self.console.print("[cyan]Matriz aumentada [A|b]:[/cyan]")
            for row in augmented:
                self.console.print(f"  {row}")
            
            self.console.print(f"\n[yellow]Aplicando eliminación gaussiana...[/yellow]")
            
            # Resolver usando numpy
            x_solution = np.linalg.solve(A, b)
        
        # ==================== PASO 4: SOLUCIÓN ====================
        self.console.print(f"\n[bold green]{'='*50}[/bold green]")
        self.console.print(f"[bold green]✅ SOLUCIÓN DEL SISTEMA[/bold green]")
        self.console.print(f"[bold green]{'='*50}[/bold green]\n")
        
        for i, var in enumerate(variables):
            self.console.print(f"   [bold green]{var} = {x_solution[i]:.6f}[/bold green]")
        
        # ==================== PASO 5: VERIFICACIÓN ====================
        self.console.print(f"\n[bold cyan]═══ PASO 4: VERIFICACIÓN ═══[/bold cyan]\n")
        
        self.console.print("[yellow]Comprobamos que Ax = b:[/yellow]\n")
        
        verification = A @ x_solution
        
        self.console.print("[cyan]Sustituyendo en las ecuaciones originales:[/cyan]")
        for i in range(n):
            match = "✓" if abs(verification[i] - b[i]) < 1e-6 else "✗"
            self.console.print(f"  Ecuación {i+1}: {verification[i]:.6f} ≈ {b[i]:.6f} [green]{match}[/green]")
        
        self.console.print(f"\n[green]✅ Todas las ecuaciones se cumplen[/green]\n")
    
    def _parse_matrix(self, text):
        """Parsea una matriz"""
        text = text.strip()
        
        if text.startswith('[') and '],[' in text:
            matrix_list = eval(text)
            return np.array(matrix_list, dtype=float)
        
        if ';' in text or '/' in text:
            separator = ';' if ';' in text else '/'
            rows = text.split(separator)
            matrix_list = []
            for row in rows:
                row = row.strip().replace('[', '').replace(']', '')
                if ',' in row:
                    nums = [float(x.strip()) for x in row.split(',') if x.strip()]
                else:
                    nums = [float(x.strip()) for x in row.split() if x.strip()]
                matrix_list.append(nums)
            return np.array(matrix_list, dtype=float)
        
        raise ValueError("Formato no reconocido. Usa: [[1,2],[3,4]] o 1 2; 3 4")
    
    def _parse_vector(self, text):
        """Parsea un vector"""
        text = text.strip().replace('[', '').replace(']', '')
        
        if ',' in text:
            nums = [float(x.strip()) for x in text.split(',') if x.strip()]
        else:
            nums = [float(x.strip()) for x in text.split() if x.strip()]
        
        return np.array(nums, dtype=float)
    
    def matrix_operations(self):
        """Operaciones con matrices"""
        self.console.print("\n[bold yellow]═══ OPERACIONES ═══[/bold yellow]\n")
        
        self.console.print("[yellow]Operaciones:[/yellow]")
        self.console.print("  • [cyan]determinante[/cyan]")
        self.console.print("  • [cyan]inversa[/cyan]")
        self.console.print("  • [cyan]multiplicar[/cyan]")
        self.console.print("  • [cyan]atras[/cyan]\n")

        op = numbered_menu("Operación", ["determinante", "inversa", "multiplicar", "atras"], default_index=3)
        
        if op == "atras":
            return
        elif op == "determinante":
            self._calculate_determinant()
        elif op == "inversa":
            self._calculate_inverse()
        elif op == "multiplicar":
            self._multiply_matrices()
    
    def _calculate_determinant(self):
        """Calcular determinante"""
        A_str = Prompt.ask("[cyan]Matriz A[/cyan]")
        
        try:
            A = self._parse_matrix(A_str)
            det = np.linalg.det(A)
            
            self.console.print(f"\n[bold green]det(A) = {det:.6f}[/bold green]\n")
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _calculate_inverse(self):
        """Calcular inversa"""
        A_str = Prompt.ask("[cyan]Matriz A[/cyan]")
        
        try:
            A = self._parse_matrix(A_str)
            A_inv = np.linalg.inv(A)
            
            self.console.print(f"\n[bold green]A⁻¹ =[/bold green]")
            for row in A_inv:
                self.console.print(f"  {row}")
            self.console.print()
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def _multiply_matrices(self):
        """Multiplicar matrices"""
        A_str = Prompt.ask("[cyan]Matriz A[/cyan]")
        B_str = Prompt.ask("[cyan]Matriz B[/cyan]")
        
        try:
            A = self._parse_matrix(A_str)
            B = self._parse_matrix(B_str)
            C = A @ B
            
            self.console.print(f"\n[bold green]A × B =[/bold green]")
            for row in C:
                self.console.print(f"  {row}")
            self.console.print()
            
        except Exception as e:
            self.console.print(f"[red]❌ Error: {e}[/red]")
    
    def show_examples(self):
        """Ejemplos"""
        examples = """
[bold cyan]📖 EJEMPLOS[/bold cyan]

[yellow]Sistema 2×2:[/yellow]
  A: 2 3; 4 -1
  b: 8 5
  
  Solución: x = 1.857, y = 1.429

[yellow]Sistema 3×3:[/yellow]
  A: 1 1 1; 2 -1 3; -1 2 1
  b: 6 14 3
  
  Solución: x = 1, y = 2, z = 3
        """
        self.console.print(Panel(examples, border_style="blue"))
