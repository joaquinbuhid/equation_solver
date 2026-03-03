"""Solucionador trigonométrico mejorado - maneja 1 y 2 variables"""
import sympy as sp
from sympy import symbols, solve, Eq, sin, cos, tan, pi, asin, acos, atan, cot, sec, csc
import numpy as np
import matplotlib.pyplot as plt
from utils.plot_helper import get_plot_path, sanitize_filename, open_plot_in_browser

class TrigonometricSystemSolver:
    """Resuelve sistemas trigonométricos con flexibilidad de variables"""
    
    def __init__(self):
        self.angle_unit = 'radians'
        self.solution_interval = (-2*pi, 2*pi)
        
    def solve_trigonometric_system(self, eq1, eq2, vars_list):
        """Resuelve sistema trigonométrico con número flexible de variables"""
        steps = []
        
        # Determinar tipo de sistema según número de variables
        if len(vars_list) == 1:
            return self._solve_single_variable_system(eq1, eq2, vars_list[0], steps)
        elif len(vars_list) == 2:
            return self._solve_two_variable_system(eq1, eq2, vars_list, steps)
        else:
            return {
                'steps': steps,
                'error': f"Solo se soportan sistemas con 1 o 2 variables. Recibido: {len(vars_list)}",
                'solutions': None
            }
    
    def _solve_single_variable_system(self, eq1, eq2, var, steps):
        """Resuelve sistema trigonométrico con una variable"""
        steps.append({
            'title': f'Sistema trigonométrico con variable {var}',
            'content': f"Expresión 1: {eq1}\nExpresión 2: {eq2}",
            'explanation': f"Sistema con una variable: {var}"
        })
        
        try:
            x = symbols(var)
            
            # Interpretar las ecuaciones
            expr1 = self._parse_trig_expression(eq1, x)
            expr2 = self._parse_trig_expression(eq2, x)
            
            steps.append({
                'title': 'Expresiones parseadas',
                'content': f"f₁({var}) = {expr1}\nf₂({var}) = {expr2}",
                'explanation': "Conversión a expresiones de SymPy"
            })
            
            # Detectar tipo de sistema
            system_type = self._detect_single_var_system_type(eq1, eq2, steps)
            
            if system_type == 'equality':
                # Resolver f1(x) = f2(x)
                equation = Eq(expr1, expr2)
                steps.append({
                    'title': 'Ecuación a resolver',
                    'content': f"{expr1} = {expr2}",
                    'explanation': f"Resolviendo cuando ambas expresiones son iguales"
                })
                
            elif system_type == 'both_zero':
                # Resolver f1(x) = 0 y f2(x) = 0
                eq1_zero = Eq(expr1, 0)
                eq2_zero = Eq(expr2, 0)
                steps.append({
                    'title': 'Sistema de ecuaciones',
                    'content': f"{expr1} = 0\n{expr2} = 0",
                    'explanation': f"Resolviendo ambas ecuaciones igual a cero"
                })
                
                # Resolver cada ecuación por separado
                sol1 = solve(eq1_zero, x)
                sol2 = solve(eq2_zero, x)
                
                steps.append({
                    'title': 'Soluciones individuales',
                    'content': f"De {expr1} = 0: {var} = {sol1}\nDe {expr2} = 0: {var} = {sol2}",
                    'explanation': "Soluciones de cada ecuación por separado"
                })
                
                # Encontrar intersección (si existe)
                common_solutions = list(set(sol1) & set(sol2))
                
                if common_solutions:
                    steps.append({
                        'title': 'Soluciones comunes',
                        'content': f"Soluciones que satisfacen ambas: {var} = {common_solutions}",
                        'explanation': "Valores que resuelven todo el sistema"
                    })
                    
                    return {
                        'steps': steps,
                        'solutions': common_solutions,
                        'individual_solutions': {'eq1': sol1, 'eq2': sol2},
                        'system_type': 'single_var_both_zero'
                    }
                else:
                    steps.append({
                        'title': 'Sin soluciones comunes',
                        'content': "No hay valores que satisfagan ambas ecuaciones simultáneamente",
                        'explanation': "Las ecuaciones no tienen soluciones en común"
                    })
                    
                    return {
                        'steps': steps,
                        'solutions': [],
                        'individual_solutions': {'eq1': sol1, 'eq2': sol2},
                        'system_type': 'single_var_no_common'
                    }
            
            else:
                # Caso por defecto: igualar las expresiones
                equation = Eq(expr1, expr2)
                steps.append({
                    'title': 'Interpretación como igualdad',
                    'content': f"{expr1} = {expr2}",
                    'explanation': f"Asumiendo que las expresiones deben ser iguales"
                })
            
            # Resolver la ecuación
            solutions = solve(equation, x)
            
            if solutions:
                steps.append({
                    'title': 'Soluciones encontradas',
                    'content': f"Soluciones: {var} = {solutions}",
                    'explanation': f"Valores de {var} que satisfacen la ecuación"
                })
                
                # Verificar soluciones
                self._verify_solutions(expr1, expr2, solutions, var, steps)
                
                # Expandir soluciones periódicas
                periodic_solutions = self._expand_single_var_periodic(solutions, var, steps)
                
                return {
                    'steps': steps,
                    'solutions': solutions,
                    'periodic_solutions': periodic_solutions,
                    'system_type': 'single_var_equality'
                }
            else:
                steps.append({
                    'title': 'Sin soluciones',
                    'content': "No se encontraron soluciones",
                    'explanation': "La ecuación no tiene soluciones reales"
                })
                
                return {
                    'steps': steps,
                    'solutions': [],
                    'system_type': 'single_var_no_solution'
                }
                
        except Exception as e:
            steps.append({
                'title': 'Error en resolución',
                'content': f"Error: {str(e)}",
                'explanation': "No se pudo resolver el sistema"
            })
            
            return {
                'steps': steps,
                'error': str(e),
                'solutions': None
            }
    
    def _solve_two_variable_system(self, eq1, eq2, vars_list, steps):
        """Resuelve sistema trigonométrico con dos variables"""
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
    
    def _parse_trig_expression(self, expr_str, var):
        """Parsea expresión trigonométrica con una variable"""
        # Reemplazar notaciones comunes
        expr_str = expr_str.replace('^', '**')
        expr_str = expr_str.replace('tg', 'tan')  # Notación alternativa
        
        # Convertir grados a radianes si es necesario
        expr_str = self._convert_degrees_to_radians(expr_str)
        
        try:
            return sp.sympify(expr_str, locals={str(var): var})
        except:
            # Si falla, intentar con evaluación más permisiva
            return sp.sympify(expr_str.replace(str(var), f'*{var}'))
    
    def _convert_degrees_to_radians(self, expr_str):
        """Convierte ángulos en grados a radianes"""
        import re
        
        # Buscar patrones como tan(30), sin(45), etc.
        degree_pattern = r'(sin|cos|tan|cot|sec|csc)\((\d+)\)'
        
        def replace_degrees(match):
            func = match.group(1)
            angle = int(match.group(2))
            
            # Convertir ángulos comunes
            if angle in [0, 30, 45, 60, 90, 120, 135, 150, 180, 270, 360]:
                radian_expr = f"{func}({angle}*pi/180)"
                return radian_expr
            else:
                return match.group(0)  # Mantener original si no es ángulo común
        
        return re.sub(degree_pattern, replace_degrees, expr_str)
    
    def _detect_single_var_system_type(self, eq1, eq2, steps):
        """Detecta el tipo de sistema con una variable"""
        
        # Verificar si hay signos de igualdad
        has_eq1_equal = '=' in eq1
        has_eq2_equal = '=' in eq2
        
        if has_eq1_equal and has_eq2_equal:
            steps.append({
                'title': 'Tipo de sistema detectado',
                'content': "Ambas ecuaciones tienen signo igual",
                'explanation': "Se resolverán ambas ecuaciones por separado"
            })
            return 'both_zero'
        elif has_eq1_equal or has_eq2_equal:
            steps.append({
                'title': 'Tipo de sistema detectado',
                'content': "Una ecuación tiene signo igual",
                'explanation': "Se interpretará como sistema mixto"
            })
            return 'mixed'
        else:
            steps.append({
                'title': 'Tipo de sistema detectado',
                'content': "Ambas son expresiones",
                'explanation': "Se asumirá que deben ser iguales"
            })
            return 'equality'
    
    def _verify_solutions(self, expr1, expr2, solutions, var, steps):
        """Verifica las soluciones sustituyendo en las expresiones originales"""
        if not solutions:
            return
        
        x = symbols(var)
        verification_results = []
        
        for sol in solutions[:5]:  # Verificar máximo 5 soluciones
            try:
                val1 = float(expr1.subs(x, sol).evalf())
                val2 = float(expr2.subs(x, sol).evalf())
                
                verification_results.append(f"{var} = {sol}: f₁ = {val1:.6f}, f₂ = {val2:.6f}")
                
            except:
                verification_results.append(f"{var} = {sol}: No se pudo verificar numéricamente")
        
        if verification_results:
            steps.append({
                'title': 'Verificación de soluciones',
                'content': '\n'.join(verification_results),
                'explanation': "Sustitución de soluciones en las expresiones originales"
            })
    
    def _expand_single_var_periodic(self, solutions, var, steps):
        """Expande soluciones considerando periodicidad para una variable"""
        if not solutions:
            return []
        
        x = symbols(var)
        expanded = []
        
        for sol in solutions:
            # Agregar soluciones periódicas
            for k in range(-2, 3):
                periodic_sol = sol + 2*pi*k
                
                # Verificar si está en el intervalo
                try:
                    val = float(periodic_sol.evalf())
                    if self.solution_interval[0] <= val <= self.solution_interval[1]:
                        expanded.append(periodic_sol)
                except:
                    continue
        
        if expanded and len(expanded) > len(solutions):
            steps.append({
                'title': f'Soluciones periódicas para {var}',
                'content': f"Encontradas {len(expanded)} soluciones considerando periodicidad 2π",
                'explanation': f"En el intervalo [{self.solution_interval[0]:.2f}, {self.solution_interval[1]:.2f}]"
            })
        
        return expanded
    
    # Mantener métodos existentes para compatibilidad
    def solve_2x2_trigonometric(self, eq1, eq2, vars_list):
        """Método de compatibilidad - delega al método principal"""
        return self.solve_trigonometric_system(eq1, eq2, vars_list)
    
    def _parse_trig_equation(self, equation_str):
        """Parsea ecuación trigonométrica (método existente)"""
        eq_str = equation_str.replace('^', '**')
        
        if '=' in eq_str:
            left, right = eq_str.split('=')
            return sp.sympify(f"({left}) - ({right})")
        else:
            return sp.sympify(eq_str)
    
    def _apply_trig_identities(self, eq1, eq2, steps):
        """Aplica identidades trigonométricas (método existente)"""
        try:
            eq1_simplified = sp.trigsimp(eq1.lhs)
            eq2_simplified = sp.trigsimp(eq2.lhs)
            
            if eq1_simplified != eq1.lhs or eq2_simplified != eq2.lhs:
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
        """Expande soluciones periódicas (método existente para 2 variables)"""
        if not solutions:
            return []
        
        expanded_solutions = []
        x, y = symbols(vars_list)
        
        for sol in solutions if isinstance(solutions, list) else [solutions]:
            if isinstance(sol, dict):
                x_val = sol.get(x)
                y_val = sol.get(y)
                
                if x_val is not None and y_val is not None:
                    for k in range(-2, 3):
                        for j in range(-2, 3):
                            x_periodic = x_val + 2*pi*k
                            y_periodic = y_val + 2*pi*j
                            
                            if (self.solution_interval[0] <= x_periodic <= self.solution_interval[1] and
                                self.solution_interval[0] <= y_periodic <= self.solution_interval[1]):
                                expanded_solutions.append({x: x_periodic, y: y_periodic})
        
        if expanded_solutions:
            content_lines = []
            for i, sol in enumerate(expanded_solutions[:6], 1):
                x_val = sol[x]
                y_val = sol[y]
                content_lines.append(f"Solución {i}: {vars_list[0]} = {x_val}, {vars_list[1]} = {y_val}")
            
            if len(expanded_solutions) > 6:
                content_lines.append(f"... y {len(expanded_solutions) - 6} soluciones más")
            
            steps.append({
                'title': 'Soluciones periódicas',
                'content': '\n'.join(content_lines),
                'explanation': f"Considerando periodicidad 2π, encontradas {len(expanded_solutions)} soluciones"
            })
        
        return expanded_solutions
    
    def _solve_numerically(self, eq1, eq2, vars_list, steps):
        """Resuelve numéricamente (método existente)"""
        x, y = symbols(vars_list)
        numeric_solutions = []
        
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
    
    def solve_special_trig_systems(self, system_type, **params):
        """Resuelve sistemas especiales (método existente)"""
        steps = []
        
        if system_type == 'sin_cos_linear':
            return self._solve_sin_cos_linear(params, steps)
        elif system_type == 'angle_sum':
            return self._solve_angle_sum_system(params, steps)
        else:
            return {'error': 'Tipo de sistema no reconocido'}
    
    def _solve_sin_cos_linear(self, params, steps):
        """Resuelve sistemas lineales en sin/cos (método existente)"""
        x = symbols('x')
        
        a, b, c = params.get('eq1_coeffs', [1, 1, sp.sqrt(2)])
        d, e, f = params.get('eq2_coeffs', [1, -1, 0])
        
        steps.append({
            'title': 'Sistema lineal en sin(x) y cos(x)',
            'content': f"{a}*sin(x) + {b}*cos(x) = {c}\n{d}*sin(x) + {e}*cos(x) = {f}",
            'explanation': "Sistema lineal en funciones trigonométricas"
        })
        
        s, c_var = symbols('s c')
        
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
            
            identity_check = sin_val**2 + cos_val**2
            identity_simplified = sp.simplify(identity_check)
            
            steps.append({
                'title': 'Verificación de identidad fundamental',
                'content': f"sin²(x) + cos²(x) = {identity_simplified}",
                'explanation': "Debe ser igual a 1 para soluciones válidas"
            })
            
            if sp.simplify(identity_simplified - 1) == 0:
                try:
                    x_from_sin = asin(sin_val)
                    x_solutions = [x_from_sin, pi - x_from_sin]
                except:
                    x_solutions = []
                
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
        """Resuelve sistemas con suma de ángulos (método existente)"""
        x, y = symbols('x y')
        
        sum_val = params.get('sum_value', sp.Rational(1, 2))
        diff_val = params.get('diff_value', sp.sqrt(3)/2)
        
        steps.append({
            'title': 'Sistema de suma y diferencia de ángulos',
            'content': f"sin(x + y) = {sum_val}\ncos(x - y) = {diff_val}",
            'explanation': "Sistema con suma y diferencia de ángulos"
        })
        
        angle_sum = asin(sum_val)
        angle_diff = acos(diff_val)
        
        steps.append({
            'title': 'Ángulos suma y diferencia',
            'content': f"x + y = {angle_sum}\nx - y = {angle_diff}",
            'explanation': "Ángulos principales"
        })
        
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
        """Grafica sistema trigonométrico (método existente)"""
        try:
            # Si solo hay una variable, crear gráfica 1D
            if len(vars_list) == 1:
                return self._plot_single_var_system(eq1, eq2, vars_list[0], x_range)
            else:
                return self._plot_two_var_system(eq1, eq2, vars_list, x_range, y_range)
        except Exception as e:
            print(f"Error generando gráfica: {e}")
            return None
    
    def _plot_single_var_system(self, eq1, eq2, var, x_range):
        """Grafica sistema con una variable"""
        try:
            x = symbols(var)
            
            expr1 = self._parse_trig_expression(eq1, x)
            expr2 = self._parse_trig_expression(eq2, x)
            
            fig, ax = plt.subplots(figsize=(12, 8))
            
            x_vals = np.linspace(x_range[0], x_range[1], 1000)
            
            expr1_lambdified = sp.lambdify(x, expr1, 'numpy')
            expr2_lambdified = sp.lambdify(x, expr2, 'numpy')
            
            y1_vals = [expr1_lambdified(x_val) for x_val in x_vals]
            y2_vals = [expr2_lambdified(x_val) for x_val in x_vals]
            
            ax.plot(x_vals, y1_vals, 'b-', linewidth=2, label=f'f₁({var}) = {eq1}')
            ax.plot(x_vals, y2_vals, 'r-', linewidth=2, label=f'f₂({var}) = {eq2}')
            
            ax.axhline(y=0, color='k', linewidth=0.5, alpha=0.7)
            ax.axvline(x=0, color='k', linewidth=0.5, alpha=0.7)
            ax.grid(True, alpha=0.3)
            ax.set_xlabel(f'{var} (radianes)', fontsize=12, fontweight='bold')
            ax.set_ylabel('f(x)', fontsize=12, fontweight='bold')
            ax.set_title('Sistema Trigonométrico - Una Variable', fontsize=14, fontweight='bold')
            ax.legend()

            # Guardar con nombre descriptivo
            eq1_name = sanitize_filename(eq1)
            eq2_name = sanitize_filename(eq2)
            filename = get_plot_path(f'sistema_trig_{eq1_name}_y_{eq2_name}_{var}.png')
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            plt.close()

            # Abrir en navegador
            open_plot_in_browser(filename)

            return filename
            
        except Exception as e:
            print(f"Error en gráfica una variable: {e}")
            return None
    
    def _plot_two_var_system(self, eq1, eq2, vars_list, x_range, y_range):
        """Grafica sistema con dos variables (método existente)"""
        try:
            x, y = symbols(vars_list)
            
            eq1_expr = self._parse_trig_equation(eq1)
            eq2_expr = self._parse_trig_equation(eq2)
            
            fig, ax = plt.subplots(figsize=(12, 10))
            
            x_vals = np.linspace(x_range[0], x_range[1], 400)
            y_vals = np.linspace(y_range[0], y_range[1], 400)
            X, Y = np.meshgrid(x_vals, y_vals)
            
            eq1_lambdified = sp.lambdify([x, y], eq1_expr, 'numpy')
            eq2_lambdified = sp.lambdify([x, y], eq2_expr, 'numpy')
            
            Z1 = eq1_lambdified(X, Y)
            Z2 = eq2_lambdified(X, Y)
            
            ax.contour(X, Y, Z1, levels=[0], colors=['blue'], linewidths=2)
            ax.contour(X, Y, Z2, levels=[0], colors=['red'], linewidths=2)
            
            ax.grid(True, alpha=0.3)
            ax.set_xlabel(f'{vars_list[0]} (radianes)', fontsize=12, fontweight='bold')
            ax.set_ylabel(f'{vars_list[1]} (radianes)', fontsize=12, fontweight='bold')
            ax.set_title('Sistema Trigonométrico - Dos Variables', fontsize=14, fontweight='bold')
            
            ax.set_xticks([-2*pi, -pi, -pi/2, 0, pi/2, pi, 2*pi])
            ax.set_xticklabels(['-2π', '-π', '-π/2', '0', 'π/2', 'π', '2π'])
            ax.set_yticks([-2*pi, -pi, -pi/2, 0, pi/2, pi, 2*pi])
            ax.set_yticklabels(['-2π', '-π', '-π/2', '0', 'π/2', 'π', '2π'])
            
            plt.tight_layout()

            # Guardar con nombre descriptivo
            eq1_name = sanitize_filename(eq1)
            eq2_name = sanitize_filename(eq2)
            filename = get_plot_path(f'sistema_trig_{eq1_name}_y_{eq2_name}_{vars_list[0]}_{vars_list[1]}.png')
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            plt.close()

            # Abrir en navegador
            open_plot_in_browser(filename)

            return filename
            
        except Exception as e:
            print(f"Error en gráfica dos variables: {e}")
            return None
