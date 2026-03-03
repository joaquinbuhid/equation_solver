"""Solucionador de sistemas de ecuaciones no lineales"""
import sympy as sp
from sympy import symbols, solve, Eq, nsolve
import numpy as np
import matplotlib.pyplot as plt
from utils.plot_helper import get_plot_path, sanitize_filename, open_plot_in_browser

class NonlinearSystemSolver:
    """Resuelve sistemas de ecuaciones no lineales"""
    
    def solve_2x2_nonlinear(self, eq1, eq2, vars_list=['x', 'y']):
        """Resuelve sistema 2x2 no lineal"""
        steps = []
        
        x, y = symbols(vars_list)
        
        steps.append({
            'title': 'Sistema no lineal 2×2',
            'content': f"Ecuación 1: {eq1}\nEcuación 2: {eq2}",
            'explanation': "Sistema de ecuaciones no lineales"
        })
        
        try:
            # Parsear ecuaciones
            if '=' in eq1:
                left1, right1 = eq1.split('=')
                eq1_expr = sp.sympify(f"({left1}) - ({right1})")
            else:
                eq1_expr = sp.sympify(eq1)
            
            if '=' in eq2:
                left2, right2 = eq2.split('=')
                eq2_expr = sp.sympify(f"({left2}) - ({right2})")
            else:
                eq2_expr = sp.sympify(eq2)
            
            steps.append({
                'title': 'Ecuaciones en forma f(x,y) = 0',
                'content': f"f₁(x,y) = {eq1_expr} = 0\nf₂(x,y) = {eq2_expr} = 0",
                'explanation': "Forma estándar para sistemas no lineales"
            })
            
            # Intentar solución simbólica
            equations = [Eq(eq1_expr, 0), Eq(eq2_expr, 0)]
            
            try:
                solutions = solve(equations, [x, y])
                
                if solutions:
                    if isinstance(solutions, dict):
                        solutions = [solutions]
                    
                    steps.append({
                        'title': 'Soluciones encontradas',
                        'content': f"Número de soluciones: {len(solutions)}",
                        'explanation': "Soluciones del sistema no lineal"
                    })
                    
                    for i, sol in enumerate(solutions, 1):
                        if isinstance(sol, dict):
                            x_val = sol.get(x, 'No definido')
                            y_val = sol.get(y, 'No definido')
                        else:
                            x_val, y_val = sol if len(sol) == 2 else (sol[0], 'No definido')
                        
                        steps.append({
                            'title': f'Solución {i}',
                            'content': f"{vars_list[0]} = {x_val}\n{vars_list[1]} = {y_val}",
                            'explanation': f"Punto de intersección {i}"
                        })
                    
                    return {
                        'steps': steps,
                        'solutions': solutions,
                        'system_type': '2x2_nonlinear',
                        'method': 'symbolic'
                    }
                
            except Exception as e:
                steps.append({
                    'title': 'Solución simbólica no disponible',
                    'content': f"Error: {str(e)}",
                    'explanation': "Intentando métodos numéricos..."
                })
            
            # Método numérico (requiere punto inicial)
            steps.append({
                'title': 'Método numérico',
                'content': "Usando aproximación numérica",
                'explanation': "Para sistemas complejos se requieren métodos numéricos"
            })
            
            # Intentar con algunos puntos iniciales
            initial_guesses = [(0, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]
            numeric_solutions = []
            
            for guess in initial_guesses:
                try:
                    sol = nsolve(equations, [x, y], guess)
                    if sol not in numeric_solutions:
                        numeric_solutions.append(sol)
                except:
                    continue
            
            if numeric_solutions:
                steps.append({
                    'title': 'Soluciones numéricas encontradas',
                    'content': f"Encontradas {len(numeric_solutions)} soluciones",
                    'explanation': "Aproximaciones numéricas"
                })
                
                for i, sol in enumerate(numeric_solutions, 1):
                    steps.append({
                        'title': f'Solución numérica {i}',
                        'content': f"{vars_list[0]} ≈ {float(sol[0]):.6f}\n{vars_list[1]} ≈ {float(sol[1]):.6f}",
                        'explanation': f"Aproximación numérica {i}"
                    })
                
                return {
                    'steps': steps,
                    'solutions': numeric_solutions,
                    'system_type': '2x2_nonlinear',
                    'method': 'numeric'
                }
            
            # Si no se encontraron soluciones
            steps.append({
                'title': 'Sin soluciones encontradas',
                'content': "No se pudieron encontrar soluciones",
                'explanation': "El sistema puede no tener soluciones reales"
            })
            
            return {
                'steps': steps,
                'solutions': [],
                'system_type': '2x2_nonlinear',
                'method': 'failed'
            }
            
        except Exception as e:
            return {
                'steps': steps,
                'error': f"Error: {str(e)}",
                'solutions': None
            }
    
    def analyze_system_graphically(self, eq1, eq2, vars_list=['x', 'y'], x_range=(-10, 10), y_range=(-10, 10)):
        """Analiza sistema gráficamente"""
        try:
            x, y = symbols(vars_list)
            
            # Parsear ecuaciones para graficar
            if '=' in eq1:
                left1, right1 = eq1.split('=')
                eq1_for_plot = f"({left1}) - ({right1})"
            else:
                eq1_for_plot = eq1
            
            if '=' in eq2:
                left2, right2 = eq2.split('=')
                eq2_for_plot = f"({left2}) - ({right2})"
            else:
                eq2_for_plot = eq2
            
            # Crear gráfica
            fig, ax = plt.subplots(figsize=(10, 8))
            
            # Crear malla de puntos
            x_vals = np.linspace(x_range[0], x_range[1], 400)
            y_vals = np.linspace(y_range[0], y_range[1], 400)
            X, Y = np.meshgrid(x_vals, y_vals)
            
            # Evaluar ecuaciones
            eq1_lambdified = sp.lambdify([x, y], sp.sympify(eq1_for_plot), 'numpy')
            eq2_lambdified = sp.lambdify([x, y], sp.sympify(eq2_for_plot), 'numpy')
            
            Z1 = eq1_lambdified(X, Y)
            Z2 = eq2_lambdified(X, Y)
            
            # Graficar curvas de nivel (donde f(x,y) = 0)
            ax.contour(X, Y, Z1, levels=[0], colors=['blue'], linewidths=2)
            ax.contour(X, Y, Z2, levels=[0], colors=['red'], linewidths=2)

            # Configurar gráfica
            ax.grid(True, alpha=0.3)
            ax.set_xlabel(vars_list[0], fontsize=12, fontweight='bold')
            ax.set_ylabel(vars_list[1], fontsize=12, fontweight='bold')
            ax.set_title('Sistema de Ecuaciones - Análisis Gráfico', fontsize=14, fontweight='bold')

            # Crear leyenda con proxy artists
            from matplotlib.lines import Line2D
            legend_elements = [
                Line2D([0], [0], color='blue', linewidth=2, label=f'Ecuación 1: {eq1}'),
                Line2D([0], [0], color='red', linewidth=2, label=f'Ecuación 2: {eq2}')
            ]
            ax.legend(handles=legend_elements)

            # Guardar gráfica con nombre descriptivo
            eq1_name = sanitize_filename(eq1)
            eq2_name = sanitize_filename(eq2)
            filename = get_plot_path(f'sistema_nolineal_{eq1_name}_y_{eq2_name}.png')
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            plt.close()

            # Abrir en navegador
            open_plot_in_browser(filename)

            return filename
            
        except Exception as e:
            print(f"Error generando gráfica: {e}")
            return None
