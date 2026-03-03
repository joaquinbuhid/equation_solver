"""Solucionador especializado para sistemas de ecuaciones trigonométricas"""
import sympy as sp
from sympy import symbols, solve, Eq, sin, cos, tan, pi, asin, acos, atan
import numpy as np
import matplotlib.pyplot as plt
from utils.plot_helper import get_plot_path

class TrigonometricSystemSolver:
    """Resuelve sistemas de ecuaciones trigonométricas"""
    
    def __init__(self):
        self.angle_unit = 'radians'  # 'radians' o 'degrees'
        self.solution_interval = (-2*pi, 2*pi)  # Intervalo de soluciones
        
    def solve_2x2_trigonometric(self, eq1, eq2, vars_list=['x', 'y']):
        """Resuelve sistema trigonométrico 2×2"""
        steps = []
        
        x, y = symbols(vars_list)
        
        steps.append({
            'title': 'Sistema trigonométrico 2×2',
            'content': f"Ecuación 1: {eq1}\nEcuación 2: {eq2}",
            'explanation': "Sistema con funciones trigonométricas"
        })
        
        try:
            # Parsear ecuaciones
            eq1_expr = self._parse_trig_equation(eq1)
            eq2_expr = self._parse_trig_equation(eq2)
            
            steps.append({
                'title': 'Ecuaciones parseadas',
                'content': f"f₁(x,y) = {eq1_expr} = 0\nf₂(x,y) = {eq2_expr} = 0",
                'explanation': "Conversión a forma estándar trigonométrica"
            })
            
            # Crear ecuaciones de SymPy
            equation1 = Eq(eq1_expr, 0)
            equation2 = Eq(eq2_expr, 0)
            
            # Intentar simplificación usando identidades
            simplified_eqs = self._apply_trig_identities(equation1, equation2, steps)
            
            # Resolver simbólicamente
            try:
                solutions = solve([equation1, equation2], [x, y])
                
                if solutions:
                    steps.append({
                        'title': 'Soluciones simbólicas encontradas',
                        'content': f"Soluciones base: {solutions}",
                        'explanation': "Soluciones principales antes de considerar periodicidad"
                    })
                    
                    # Expandir soluciones considerando periodicidad
                    periodic_solutions = self._expand_periodic_solutions(solutions, vars_list, steps)
                    
                    return {
                        'steps': steps,
                        'solutions': solutions,
                        'periodic_solutions': periodic_solutions,
                        'system_type': '2x2_trigonometric',
                        'method': 'symbolic'
                    }
                
            except Exception as e:
                steps.append({
                    'title': 'Solución simbólica falló',
                    'content': f"Error: {str(e)}",
                    'explanation': "Intentando métodos numéricos..."
                })
            
            # Método numérico con múltiples puntos iniciales
            numeric_solutions = self._solve_numerically(equation1, equation2, vars_list, steps)
            
            return {
                'steps': steps,
                'solutions': numeric_solutions,
                'system_type': '2x2_trigonometric',
                'method': 'numeric'
            }
            
        except Exception as e:
            return {
                'steps': steps,
                'error': f"Error: {str(e)}",
                'solutions': None
            }
    
    def solve_special_trig_systems(self, system_type, **params):
        """Resuelve sistemas trigonométricos especiales"""
        steps = []
        
        if system_type == 'sin_cos_linear':
            return self._solve_sin_cos_linear(params, steps)
        elif system_type == 'angle_sum':
            return self._solve_angle_sum_system(params, steps)
        elif system_type == 'product_to_sum':
            return self._solve_product_sum_system(params, steps)
        elif system_type == 'double_angle':
            return self._solve_double_angle_system(params, steps)
        else:
            return {'error': 'Tipo de sistema no reconocido'}
    
    def _parse_trig_equation(self, equation_str):
        """Parsea ecuación trigonométrica"""
        # Reemplazar funciones trigonométricas
        eq_str = equation_str.replace('^', '**')
        
        # Manejar el signo igual
        if '=' in eq_str:
            left, right = eq_str.split('=')
            return sp.sympify(f"({left}) - ({right})")
        else:
            return sp.sympify(eq_str)
    
    def _apply_trig_identities(self, eq1, eq2, steps):
        """Aplica identidades trigonométricas para simplificar"""
        
        # Identidades básicas que pueden ayudar
        identities_applied = []
        
        # Intentar simplificar con trigsimp
        try:
            eq1_simplified = sp.trigsimp(eq1.lhs)
            eq2_simplified = sp.trigsimp(eq2.lhs)
            
            if eq1_simplified != eq1.lhs or eq2_simplified != eq2.lhs:
                identities_applied.append("Simplificación trigonométrica básica")
                
                steps.append({
                    'title': 'Aplicación de identidades trigonométricas',
                    'content': f"Ecuación 1 simplificada: {eq1_simplified} = 0\nEcuación 2 simplificada: {eq2_simplified} = 0",
                    'explanation': "Usando identidades para simplificar"
                })
                
                return Eq(eq1_simplified, 0), Eq(eq2_simplified, 0)
        except:
            pass
        
        return eq1, eq2
    
    def _expand_periodic_solutions(self, solutions, vars_list, steps):
        """Expande soluciones considerando periodicidad trigonométrica"""
        
        if not solutions:
            return []
        
        expanded_solutions = []
        x, y = symbols(vars_list)
        
        # Para cada solución base
        for sol in solutions if isinstance(solutions, list) else [solutions]:
            if isinstance(sol, dict):
                x_val = sol.get(x)
                y_val = sol.get(y)
                
                if x_val is not None and y_val is not None:
                    # Generar soluciones periódicas
                    for k in range(-2, 3):  # -2π a 2π
                        for j in range(-2, 3):
                            x_periodic = x_val + 2*pi*k
                            y_periodic = y_val + 2*pi*j
                            
                            # Verificar si está en el intervalo deseado
                            if (self.solution_interval[0] <= x_periodic <= self.solution_interval[1] and
                                self.solution_interval[0] <= y_periodic <= self.solution_interval[1]):
                                expanded_solutions.append({x: x_periodic, y: y_periodic})
        
        if expanded_solutions:
            # Mostrar algunas soluciones periódicas
            content_lines = []
            for i, sol in enumerate(expanded_solutions[:6], 1):  # Mostrar solo las primeras 6
                x_val = sol[x]
                y_val = sol[y]
                content_lines.append(f"Solución {i}: {vars_list[0]} = {x_val}, {vars_list[1]} = {y_val}")
            
            if len(expanded_solutions) > 6:
                content_lines.append(f"... y {len(expanded_solutions) - 6} soluciones más")
            
            steps.append({
                'title': 'Soluciones periódicas',
                'content': '\n'.join(content_lines),
                'explanation': f"Considerando periodicidad 2π, encontradas {len(expanded_solutions)} soluciones en el intervalo"
            })
        
        return expanded_solutions
    
    def _solve_numerically(self, eq1, eq2, vars_list, steps):
        """Resuelve numéricamente con múltiples puntos iniciales"""
        
        x, y = symbols(vars_list)
        numeric_solutions = []
        
        # Puntos iniciales especiales para funciones trigonométricas
        initial_points = [
            (0, 0), (pi/6, pi/6), (pi/4, pi/4), (pi/3, pi/3), (pi/2, pi/2),
            (0, pi/2), (pi/2, 0), (pi, 0), (0, pi), (pi, pi),
            (-pi/2, pi/2), (pi/2, -pi/2), (-pi, pi), (pi, -pi)
        ]
        
        successful_solves = 0
        
        for init_point in initial_points:
            try:
                from sympy import nsolve
                sol = nsolve([eq1, eq2], [x, y], init_point)
                
                # Verificar que la solución no sea duplicada
                is_duplicate = False
                for existing_sol in numeric_solutions:
                    if (abs(float(sol[0]) - float(existing_sol[0])) < 1e-6 and 
                        abs(float(sol[1]) - float(existing_sol[1])) < 1e-6):
                        is_duplicate = True
                        break
                
                if not is_duplicate:
                    numeric_solutions.append(sol)
                    successful_solves += 1
                    
            except:
                continue
        
        if numeric_solutions:
            content_lines = []
            for i, sol in enumerate(numeric_solutions, 1):
                x_val = float(sol[0])
                y_val = float(sol[1])
                content_lines.append(f"Solución {i}: {vars_list[0]} ≈ {x_val:.6f}, {vars_list[1]} ≈ {y_val:.6f}")
            
            steps.append({
                'title': f'Soluciones numéricas ({len(numeric_solutions)} encontradas)',
                'content': '\n'.join(content_lines),
                'explanation': f"Usando {successful_solves} puntos iniciales exitosos"
            })
        
        return numeric_solutions
    
    def _solve_sin_cos_linear(self, params, steps):
        """Resuelve sistemas del tipo: a*sin(x) + b*cos(x) = c, d*sin(x) + e*cos(x) = f"""
        
        # Ejemplo: sin(x) + cos(x) = √2, sin(x) - cos(x) = 0
        x = symbols('x')
        
        # Parámetros del sistema
        a, b, c = params.get('eq1_coeffs', [1, 1, sp.sqrt(2)])
        d, e, f = params.get('eq2_coeffs', [1, -1, 0])
        
        steps.append({
            'title': 'Sistema lineal en sin(x) y cos(x)',
            'content': f"{a}*sin(x) + {b}*cos(x) = {c}\n{d}*sin(x) + {e}*cos(x) = {f}",
            'explanation': "Sistema lineal en funciones trigonométricas"
        })
        
        # Resolver como sistema lineal en sin(x) y cos(x)
        s, c_var = symbols('s c')  # s = sin(x), c = cos(x)
        
        # Sistema: a*s + b*c = c, d*s + e*c = f
        linear_system = [
            Eq(a*s + b*c_var, c),
            Eq(d*s + e*c_var, f)
        ]
        
        linear_solution = solve(linear_system, [s, c_var])
        
        if linear_solution:
            sin_val = linear_solution[s]
            cos_val = linear_solution[c_var]
            
            steps.append({
                'title': 'Solución del sistema lineal',
                'content': f"sin(x) = {sin_val}\ncos(x) = {cos_val}",
                'explanation': "Valores de sin(x) y cos(x)"
            })
            
            # Verificar identidad fundamental: sin²(x) + cos²(x) = 1
            identity_check = sin_val**2 + cos_val**2
            identity_simplified = sp.simplify(identity_check)
            
            steps.append({
                'title': 'Verificación de identidad fundamental',
                'content': f"sin²(x) + cos²(x) = {identity_simplified}",
                'explanation': "Debe ser igual a 1 para soluciones válidas"
            })
            
            if sp.simplify(identity_simplified - 1) == 0:
                # Encontrar valores de x
                x_solutions = []
                
                # Usar arcsin y verificar con cos
                try:
                    x_from_sin = asin(sin_val)
                    x_solutions.append(x_from_sin)
                    x_solutions.append(pi - x_from_sin)  # Solución complementaria
                except:
                    pass
                
                steps.append({
                    'title': 'Soluciones para x',
                    'content': f"x = {x_solutions}",
                    'explanation': "Valores de x que satisfacen el sistema"
                })
                
                return {
                    'steps': steps,
                    'solutions': x_solutions,
                    'sin_cos_values': {'sin': sin_val, 'cos': cos_val},
                    'system_type': 'sin_cos_linear'
                }
            else:
                steps.append({
                    'title': 'Sistema inconsistente',
                    'content': f"La identidad fundamental no se satisface: {identity_simplified} ≠ 1",
                    'explanation': "No hay soluciones reales"
                })
                
                return {
                    'steps': steps,
                    'solutions': [],
                    'system_type': 'sin_cos_linear_inconsistent'
                }
        
        return {'steps': steps, 'error': 'No se pudo resolver el sistema lineal'}
    
    def _solve_angle_sum_system(self, params, steps):
        """Resuelve sistemas con sumas de ángulos"""
        
        # Ejemplo: sin(x+y) = 1/2, cos(x-y) = √3/2
        x, y = symbols('x y')
        
        sum_val = params.get('sum_value', sp.Rational(1, 2))
        diff_val = params.get('diff_value', sp.sqrt(3)/2)
        
        steps.append({
            'title': 'Sistema de suma y diferencia de ángulos',
            'content': f"sin(x + y) = {sum_val}\ncos(x - y) = {diff_val}",
            'explanation': "Sistema con suma y diferencia de ángulos"
        })
        
        # Resolver para (x+y) y (x-y)
        angle_sum = asin(sum_val)
        angle_diff = acos(diff_val)
        
        steps.append({
            'title': 'Ángulos suma y diferencia',
            'content': f"x + y = {angle_sum}\nx - y = {angle_diff}",
            'explanation': "Ángulos principales"
        })
        
        # Resolver sistema lineal para x e y
        x_solution = (angle_sum + angle_diff) / 2
        y_solution = (angle_sum - angle_diff) / 2
        
        steps.append({
            'title': 'Solución del sistema',
            'content': f"x = {x_solution}\ny = {y_solution}",
            'explanation': "Solución principal"
        })
        
        return {
            'steps': steps,
            'solutions': {x: x_solution, y: y_solution},
            'system_type': 'angle_sum'
        }
    
    def plot_trig_system(self, eq1, eq2, vars_list=['x', 'y'], x_range=(-2*pi, 2*pi), y_range=(-2*pi, 2*pi)):
        """Grafica sistema trigonométrico"""
        
        try:
            x, y = symbols(vars_list)
            
            # Parsear ecuaciones
            eq1_expr = self._parse_trig_equation(eq1)
            eq2_expr = self._parse_trig_equation(eq2)
            
            # Crear gráfica
            fig, ax = plt.subplots(figsize=(12, 10))
            
            # Crear malla de puntos
            x_vals = np.linspace(x_range[0], x_range[1], 400)
            y_vals = np.linspace(y_range[0], y_range[1], 400)
            X, Y = np.meshgrid(x_vals, y_vals)
            
            # Evaluar ecuaciones
            eq1_lambdified = sp.lambdify([x, y], eq1_expr, modules=['numpy'])
            eq2_lambdified = sp.lambdify([x, y], eq2_expr, modules=['numpy'])
            
            Z1 = eq1_lambdified(X, Y)
            Z2 = eq2_lambdified(X, Y)
            
            # Graficar curvas de nivel
            contour1 = ax.contour(X, Y, Z1, levels=[0], colors=['blue'], linewidths=2)
            contour2 = ax.contour(X, Y, Z2, levels=[0], colors=['red'], linewidths=2)
            
            # Configurar gráfica
            ax.grid(True, alpha=0.3)
            ax.set_xlabel(f'{vars_list[0]} (radianes)', fontsize=12, fontweight='bold')
            ax.set_ylabel(f'{vars_list[1]} (radianes)', fontsize=12, fontweight='bold')
            ax.set_title('Sistema Trigonométrico - Análisis Gráfico', fontsize=14, fontweight='bold')
            
            # Agregar líneas de referencia importantes
            ax.axhline(y=0, color='k', linewidth=0.5, alpha=0.5)
            ax.axvline(x=0, color='k', linewidth=0.5, alpha=0.5)
            ax.axhline(y=pi, color='k', linewidth=0.5, alpha=0.3, linestyle='--')
            ax.axvline(x=pi, color='k', linewidth=0.5, alpha=0.3, linestyle='--')
            ax.axhline(y=-pi, color='k', linewidth=0.5, alpha=0.3, linestyle='--')
            ax.axvline(x=-pi, color='k', linewidth=0.5, alpha=0.3, linestyle='--')
            
            # Etiquetas para valores importantes
            ax.set_xticks([-2*pi, -pi, -pi/2, 0, pi/2, pi, 2*pi])
            ax.set_xticklabels(['-2π', '-π', '-π/2', '0', 'π/2', 'π', '2π'])
            ax.set_yticks([-2*pi, -pi, -pi/2, 0, pi/2, pi, 2*pi])
            ax.set_yticklabels(['-2π', '-π', '-π/2', '0', 'π/2', 'π', '2π'])
            
            # Leyenda
            blue_line = plt.Line2D([0], [0], color='blue', linewidth=2, label=f'Ecuación 1: {eq1}')
            red_line = plt.Line2D([0], [0], color='red', linewidth=2, label=f'Ecuación 2: {eq2}')
            ax.legend(handles=[blue_line, red_line])
            
            plt.tight_layout()

            # Guardar gráfica
            filename = get_plot_path('sistema_trigonometrico_grafica.png')
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            plt.close()

            return filename
            
        except Exception as e:
            print(f"Error generando gráfica trigonométrica: {e}")
            return None
