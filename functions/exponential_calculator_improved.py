"""Calculadora exponencial mejorada para ecuaciones complejas"""
import sympy as sp
from sympy import symbols, solve, Eq, exp, log, simplify, expand, factor
import numpy as np
from scipy.optimize import fsolve, brentq
import matplotlib.pyplot as plt
from utils.plot_helper import get_plot_path, sanitize_filename, open_plot_in_browser

class ExponentialCalculator:
    """Calculadora exponencial con métodos avanzados"""
    
    def __init__(self):
        self.x = symbols('x')
    
    def solve_equation(self, equation_str):
        """Resuelve ecuaciones exponenciales complejas"""
        steps = []
        
        # Paso 1: Parsear ecuación
        steps.append({
            'title': '📝 Ecuación exponencial',
            'content': equation_str,
            'explanation': 'Ecuación exponencial a resolver'
        })
        
        try:
            # Parsear la ecuación
            if '=' in equation_str:
                left, right = equation_str.split('=')
                equation = Eq(sp.sympify(left), sp.sympify(right))
            else:
                equation = Eq(sp.sympify(equation_str), 0)
            
            steps.append({
                'title': '📋 Ecuación parseada',
                'content': str(equation),
                'explanation': 'Ecuación convertida a formato simbólico'
            })
            
            # Paso 2: Intentar simplificación algebraica
            simplified_eq = self._algebraic_simplification(equation, steps)
            
            # Paso 3: Resolver simbólicamente
            solutions = self._symbolic_solve(simplified_eq, steps)
            
            if solutions:
                # Verificar soluciones
                verified_solutions = self._verify_solutions(equation, solutions, steps)
                
                return {
                    'steps': steps,
                    'solutions': verified_solutions,
                    'original_equation': equation,
                    'method': 'symbolic'
                }
            
            # Paso 4: Si falla simbólicamente, usar métodos numéricos
            numeric_solutions = self._numeric_solve(equation, steps)
            
            if numeric_solutions:
                return {
                    'steps': steps,
                    'solutions': numeric_solutions,
                    'original_equation': equation,
                    'method': 'numeric'
                }
            
            # Paso 5: Análisis gráfico para encontrar aproximaciones
            graphical_solutions = self._graphical_analysis(equation, steps)
            
            return {
                'steps': steps,
                'solutions': graphical_solutions,
                'original_equation': equation,
                'method': 'graphical'
            }
            
        except Exception as e:
            steps.append({
                'title': '❌ Error',
                'content': str(e),
                'explanation': 'Error en la resolución'
            })
            
            return {
                'steps': steps,
                'solutions': [],
                'error': str(e)
            }
    
    def _algebraic_simplification(self, equation, steps):
        """Simplificación algebraica de la ecuación"""
        
        try:
            # Reorganizar a la forma f(x) = 0
            expr = equation.lhs - equation.rhs
            
            steps.append({
                'title': '➡️ Reorganizar',
                'content': f"{expr} = 0",
                'explanation': "Pasamos todo al lado izquierdo"
            })
            
            # Intentar simplificar
            simplified = simplify(expr)
            
            if simplified != expr:
                steps.append({
                    'title': '🔄 Simplificación',
                    'content': f"{simplified} = 0",
                    'explanation': "Expresión simplificada algebraicamente"
                })
                
                return Eq(simplified, 0)
            
            # Intentar factorizar
            try:
                factored = factor(expr)
                if factored != expr:
                    steps.append({
                        'title': '📦 Factorización',
                        'content': f"{factored} = 0",
                        'explanation': "Expresión factorizada"
                    })
                    
                    return Eq(factored, 0)
            except:
                pass
            
            # Intentar expandir
            try:
                expanded = expand(expr)
                if expanded != expr and len(str(expanded)) < len(str(expr)):
                    steps.append({
                        'title': '📖 Expansión',
                        'content': f"{expanded} = 0",
                        'explanation': "Expresión expandida"
                    })
                    
                    return Eq(expanded, 0)
            except:
                pass
            
            return equation
            
        except Exception as e:
            steps.append({
                'title': '⚠️ Simplificación fallida',
                'content': f"Error: {str(e)}",
                'explanation': "Continuando con la ecuación original"
            })
            
            return equation
    
    def _symbolic_solve(self, equation, steps):
        """Resolución simbólica mejorada"""
        
        try:
            # Intentar resolución directa
            solutions = solve(equation, self.x)
            
            if solutions:
                steps.append({
                    'title': '✅ Solución simbólica',
                    'content': f"x = {solutions}",
                    'explanation': "Soluciones encontradas algebraicamente"
                })
                
                return solutions
            
            # Intentar sustituciones comunes
            solutions = self._try_substitutions(equation, steps)
            
            if solutions:
                return solutions
            
            # Intentar cambio de variable
            solutions = self._try_variable_change(equation, steps)
            
            if solutions:
                return solutions
            
            return []
            
        except Exception as e:
            steps.append({
                'title': '⚠️ Resolución simbólica fallida',
                'content': f"Error: {str(e)}",
                'explanation': "Procediendo a métodos numéricos"
            })
            
            return []
    
    def _try_substitutions(self, equation, steps):
        """Intenta sustituciones comunes"""
        
        expr = equation.lhs
        
        # Sustitución y = 10^x
        if '10**x' in str(expr) or 'exp' in str(expr):
            steps.append({
                'title': '🔄 Intentando sustitución y = 10^x',
                'content': "Sustituyendo para simplificar",
                'explanation': "Puede convertir la ecuación exponencial en algebraica"
            })
            
            try:
                y = symbols('y')
                # Reemplazar 10^x con y
                expr_substituted = expr.subs(10**self.x, y)
                
                if expr_substituted != expr:
                    # Resolver para y
                    y_solutions = solve(Eq(expr_substituted, 0), y)
                    
                    if y_solutions:
                        steps.append({
                            'title': '🎯 Soluciones para y = 10^x',
                            'content': f"y = {y_solutions}",
                            'explanation': "Ahora resolvemos 10^x = y"
                        })
                        
                        # Convertir de vuelta a x
                        x_solutions = []
                        for y_sol in y_solutions:
                            if y_sol > 0:  # 10^x siempre es positivo
                                x_sol = log(y_sol, 10)
                                x_solutions.append(x_sol)
                        
                        if x_solutions:
                            steps.append({
                                'title': '✅ Soluciones finales',
                                'content': f"x = {x_solutions}",
                                'explanation': "Usando x = log₁₀(y)"
                            })
                            
                            return x_solutions
            except:
                pass
        
        # Sustitución y = 20^x
        if '20**x' in str(expr):
            steps.append({
                'title': '🔄 Intentando sustitución y = 20^x',
                'content': "Sustituyendo para simplificar",
                'explanation': "Puede convertir la ecuación exponencial en algebraica"
            })
            
            try:
                y = symbols('y')
                expr_substituted = expr.subs(20**self.x, y)
                
                if expr_substituted != expr:
                    y_solutions = solve(Eq(expr_substituted, 0), y)
                    
                    if y_solutions:
                        x_solutions = []
                        for y_sol in y_solutions:
                            if y_sol > 0:
                                x_sol = log(y_sol, 20)
                                x_solutions.append(x_sol)
                        
                        if x_solutions:
                            return x_solutions
            except:
                pass
        
        return []
    
    def _try_variable_change(self, equation, steps):
        """Intenta cambios de variable más complejos"""
        
        expr = equation.lhs
        
        # Para ecuaciones con 10^x y 20^x, intentar u = 10^x, v = 20^x
        if '10**x' in str(expr) and '20**x' in str(expr):
            steps.append({
                'title': '🔄 Cambio de variable múltiple',
                'content': "u = 10^x, v = 20^x donde v = 2^x * u",
                'explanation': "Aprovechando que 20^x = (2*10)^x = 2^x * 10^x"
            })
            
            try:
                u = symbols('u')
                # Notar que 20^x = (2*10)^x = 2^x * 10^x
                # Si u = 10^x, entonces 20^x = 2^x * u
                
                # Para simplificar, si u = 10^x, entonces 2^x = (20^x)/(10^x) = (20/10)^x = 2^x
                # Pero es más directo: 20^x = (2*10)^x = 2^x * 10^x = 2^x * u
                
                # Intentar una aproximación: expresar 2^x en términos de u
                # Si u = 10^x, entonces x = log₁₀(u), y 2^x = 2^(log₁₀(u)) = u^(log₁₀(2))
                
                expr_with_u = expr.subs(10**self.x, u)
                expr_with_u = expr_with_u.subs(20**self.x, u**(sp.log(20)/sp.log(10)))
                
                if expr_with_u != expr:
                    u_solutions = solve(Eq(expr_with_u, 0), u)
                    
                    if u_solutions:
                        x_solutions = []
                        for u_sol in u_solutions:
                            try:
                                if u_sol > 0:
                                    x_sol = log(u_sol, 10)
                                    x_solutions.append(x_sol)
                            except:
                                continue
                        
                        if x_solutions:
                            steps.append({
                                'title': '✅ Soluciones por cambio de variable',
                                'content': f"x = {x_solutions}",
                                'explanation': "Resultado del cambio de variable"
                            })
                            
                            return x_solutions
            except:
                pass
        
        return []
    
    def _numeric_solve(self, equation, steps):
        """Resolución numérica robusta"""
        
        steps.append({
            'title': '🔢 Método numérico',
            'content': "Usando métodos numéricos para encontrar soluciones",
            'explanation': "Cuando los métodos algebraicos fallan"
        })
        
        try:
            # Convertir a función numérica
            expr = equation.lhs
            f = sp.lambdify(self.x, expr, modules=['numpy'])
            
            # Probar múltiples puntos iniciales
            initial_guesses = [-5, -3, -2, -1, -0.5, 0, 0.5, 1, 1.5, 2, 3, 5, 10]
            solutions = []
            
            for guess in initial_guesses:
                try:
                    # Usar fsolve
                    sol = fsolve(f, guess)[0]
                    
                    # Verificar que sea una solución válida
                    if abs(f(sol)) < 1e-10:
                        # Verificar que no sea duplicada
                        is_duplicate = any(abs(sol - existing) < 1e-6 for existing in solutions)
                        if not is_duplicate:
                            solutions.append(sol)
                except:
                    continue
            
            # Intentar buscar cambios de signo para usar brentq
            try:
                x_test = np.linspace(-10, 10, 1000)
                y_test = [f(x) for x in x_test]
                
                for i in range(len(y_test)-1):
                    if y_test[i] * y_test[i+1] < 0:  # Cambio de signo
                        try:
                            root = brentq(f, x_test[i], x_test[i+1])
                            if abs(f(root)) < 1e-10:
                                is_duplicate = any(abs(root - existing) < 1e-6 for existing in solutions)
                                if not is_duplicate:
                                    solutions.append(root)
                        except:
                            continue
            except:
                pass
            
            if solutions:
                # Convertir a float y ordenar
                solutions = sorted([float(sol) for sol in solutions])
                
                steps.append({
                    'title': '✅ Soluciones numéricas',
                    'content': f"x ≈ {[f'{sol:.6f}' for sol in solutions]}",
                    'explanation': f"Encontradas {len(solutions)} soluciones numéricas"
                })
                
                return solutions
            
            return []
            
        except Exception as e:
            steps.append({
                'title': '❌ Error numérico',
                'content': str(e),
                'explanation': "Error en métodos numéricos"
            })
            
            return []
    
    def _graphical_analysis(self, equation, steps):
        """Análisis gráfico para encontrar soluciones aproximadas"""
        
        steps.append({
            'title': '📊 Análisis gráfico',
            'content': "Analizando gráficamente para encontrar intersecciones",
            'explanation': "Último recurso para ecuaciones muy complejas"
        })
        
        try:
            expr = equation.lhs
            f = sp.lambdify(self.x, expr, modules=['numpy'])
            
            # Crear gráfica
            x_vals = np.linspace(-5, 5, 1000)
            y_vals = []
            
            for x_val in x_vals:
                try:
                    y_val = f(x_val)
                    if np.isfinite(y_val):
                        y_vals.append(y_val)
                    else:
                        y_vals.append(np.nan)
                except:
                    y_vals.append(np.nan)
            
            # Buscar cruces por cero
            approximate_solutions = []
            for i in range(len(y_vals)-1):
                if not (np.isnan(y_vals[i]) or np.isnan(y_vals[i+1])):
                    if y_vals[i] * y_vals[i+1] < 0:  # Cambio de signo
                        x_approx = x_vals[i] + (x_vals[i+1] - x_vals[i]) * (-y_vals[i] / (y_vals[i+1] - y_vals[i]))
                        approximate_solutions.append(x_approx)
            
            if approximate_solutions:
                steps.append({
                    'title': '📈 Soluciones aproximadas',
                    'content': f"x ≈ {[f'{sol:.3f}' for sol in approximate_solutions]}",
                    'explanation': "Soluciones encontradas gráficamente"
                })
                
                # Guardar gráfica
                try:
                    plt.figure(figsize=(10, 6))
                    plt.plot(x_vals, y_vals, 'b-', linewidth=2, label=f'f(x) = {expr}')
                    plt.axhline(y=0, color='r', linestyle='--', alpha=0.7, label='y = 0')
                    plt.grid(True, alpha=0.3)
                    plt.xlabel('x')
                    plt.ylabel('f(x)')
                    plt.title('Análisis Gráfico de la Ecuación Exponencial')
                    plt.legend()
                    
                    # Marcar soluciones aproximadas
                    for sol in approximate_solutions:
                        plt.plot(sol, 0, 'ro', markersize=8)
                        plt.annotate(f'x≈{sol:.3f}', (sol, 0), xytext=(5, 10), 
                                   textcoords='offset points', fontsize=10)
                    
                    plt.tight_layout()

                    # Guardar con nombre descriptivo
                    eq_name = sanitize_filename(str(equation))
                    filename = get_plot_path(f'ecuacion_exponencial_{eq_name}.png')
                    plt.savefig(filename, dpi=150, bbox_inches='tight')
                    plt.close()

                    # Abrir en navegador
                    open_plot_in_browser(filename)

                    steps.append({
                        'title': '📊 Gráfica generada',
                        'content': f"Gráfica guardada: {filename}",
                        'explanation': "Visualización de la función y sus ceros"
                    })
                    
                except Exception as e:
                    print(f"Error generando gráfica: {e}")
                
                return approximate_solutions
            
            return []
            
        except Exception as e:
            steps.append({
                'title': '❌ Error gráfico',
                'content': str(e),
                'explanation': "Error en análisis gráfico"
            })
            
            return []
    
    def _verify_solutions(self, equation, solutions, steps):
        """Verifica las soluciones encontradas"""
        
        if not solutions:
            return []
        
        verified = []
        verification_results = []
        
        expr = equation.lhs
        
        for sol in solutions:
            try:
                # Sustituir la solución
                result = float(expr.subs(self.x, sol).evalf())
                
                if abs(result) < 1e-10:
                    verified.append(sol)
                    verification_results.append(f"✅ x = {sol}: f({sol}) = {result:.2e}")
                else:
                    verification_results.append(f"⚠️ x = {sol}: f({sol}) = {result:.6f}")
                    
            except Exception as e:
                verification_results.append(f"❓ x = {sol}: Error en verificación")
        
        if verification_results:
            steps.append({
                'title': '🔍 Verificación de soluciones',
                'content': '\n'.join(verification_results),
                'explanation': "Comprobando que las soluciones sean correctas"
            })
        
        return verified if verified else solutions
    
    def calculate(self, base, exponent):
        """Calcula b^e (método existente)"""
        steps = []
        
        try:
            base_val = sp.sympify(base)
            exp_val = sp.sympify(exponent)
            
            result = base_val ** exp_val
            result_simplified = sp.simplify(result)
            
            steps.append({
                'title': 'Cálculo exponencial',
                'content': f"{base}^({exponent}) = {result_simplified}",
                'explanation': f"Evaluando la potencia"
            })
            
            try:
                numeric_result = float(result_simplified.evalf())
                steps.append({
                    'title': 'Resultado numérico',
                    'content': f"≈ {numeric_result}",
                    'explanation': "Valor decimal aproximado"
                })
            except:
                numeric_result = None
            
            return {
                'steps': steps,
                'result_symbolic': result_simplified,
                'result_numeric': numeric_result
            }
            
        except Exception as e:
            return {
                'steps': steps,
                'error': str(e)
            }
