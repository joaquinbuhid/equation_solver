"""Solucionador cuadrático didáctico"""
import sympy as sp
from typing import Dict, Any, Set
from steps.step_recorder import StepRecorder
from graphs.plotter import EquationPlotter
from utils.logger import logger

class QuadraticSolver:
    def __init__(self):
        self.plotter = EquationPlotter()
    
    def solve(self, left_expr: sp.Expr, right_expr: sp.Expr, variables: Set[sp.Symbol]) -> Dict[str, Any]:
        recorder = StepRecorder()
        var = list(variables)[0]
        
        # Paso 1: Ecuación original
        equation = sp.Eq(left_expr, right_expr)
        recorder.add_step(
            "📝 Ecuación cuadrática",
            str(equation),
            "Una ecuación cuadrática tiene la forma ax² + bx + c = 0, donde a ≠ 0"
        )
        
        # Paso 2: Forma estándar
        expr = left_expr - right_expr
        expanded = sp.expand(expr)
        recorder.add_step(
            "➡️ Forma estándar",
            f"{expanded} = 0",
            f"Pasamos todos los términos al lado izquierdo y expandimos. Esto nos da la forma estándar."
        )
        
        # Paso 3: Identificar coeficientes
        poly = sp.Poly(expanded, var)
        coeffs = poly.all_coeffs()
        
        if len(coeffs) >= 3:
            a = coeffs[0]
            b = coeffs[1]
            c = coeffs[2] if len(coeffs) > 2 else 0
            
            recorder.add_step(
                "🔍 Identificar coeficientes",
                f"a = {a} (coeficiente de {var}²)\n"
                f"b = {b} (coeficiente de {var})\n"
                f"c = {c} (término independiente)",
                f"En la forma a{var}² + b{var} + c = 0, identificamos:\n"
                f"• a es el número que multiplica a {var}²\n"
                f"• b es el número que multiplica a {var}\n"
                f"• c es el número sin variable"
            )
            
            # Paso 4: Discriminante
            discriminant = b**2 - 4*a*c
            disc_simplified = sp.simplify(discriminant)
            
            recorder.add_step(
                "📐 Calcular el discriminante (Δ)",
                f"Δ = b² - 4ac\n"
                f"Δ = ({b})² - 4({a})({c})\n"
                f"Δ = {b**2} - {4*a*c}\n"
                f"Δ = {disc_simplified}",
                "El discriminante determina cuántas soluciones tiene la ecuación:\n"
                "• Si Δ > 0: dos soluciones reales diferentes\n"
                "• Si Δ = 0: una solución real doble\n"
                "• Si Δ < 0: dos soluciones complejas"
            )
            
            # Paso 5: Interpretar discriminante
            if disc_simplified > 0:
                tipo = "dos soluciones reales distintas"
                explicacion = f"Como Δ = {disc_simplified} > 0, la parábola cruza el eje X en dos puntos"
            elif disc_simplified == 0:
                tipo = "una solución real doble (raíz repetida)"
                explicacion = f"Como Δ = {disc_simplified} = 0, la parábola toca el eje X en un solo punto (el vértice)"
            else:
                tipo = "dos soluciones complejas (no reales)"
                explicacion = f"Como Δ = {disc_simplified} < 0, la parábola no cruza el eje X"
            
            recorder.add_step(
                "🎓 Interpretación del discriminante",
                tipo,
                explicacion
            )
            
            # Paso 6: Fórmula general
            recorder.add_step(
                "📚 Fórmula cuadrática",
                f"{var} = (-b ± √Δ) / (2a)\n"
                f"{var} = (-({b}) ± √{disc_simplified}) / (2·{a})\n"
                f"{var} = ({-b} ± √{disc_simplified}) / {2*a}",
                "Usamos la fórmula cuadrática general. El símbolo ± significa que tenemos dos casos:\n"
                "• Con + obtenemos la primera solución\n"
                "• Con - obtenemos la segunda solución"
            )
        
        # Paso 7: Soluciones
        solutions = sp.solve(expanded, var)
        
        if len(solutions) > 0:
            # Primera solución
            if len(solutions) >= 1:
                sol1 = solutions[0]
                recorder.add_step(
                    "🎯 Primera solución (con +)",
                    f"{var}₁ = {sol1}",
                    f"Calculamos usando el signo + en la fórmula"
                )
                
                try:
                    decimal1 = complex(sol1.evalf())
                    if decimal1.imag == 0:
                        recorder.add_step(
                            "🔢 Decimal",
                            f"{var}₁ ≈ {decimal1.real:.6f}",
                            "Aproximación decimal de la primera solución"
                        )
                    else:
                        recorder.add_step(
                            "🔢 Forma compleja",
                            f"{var}₁ ≈ {decimal1.real:.4f} + {decimal1.imag:.4f}i",
                            "Esta es una solución compleja (con parte imaginaria)"
                        )
                except (TypeError, ValueError, AttributeError) as e:
                    logger.warning(f"No se pudo convertir solución a decimal: {e}")
                except Exception as e:
                    logger.error(f"Error inesperado al evaluar solución: {e}")
            
            # Segunda solución
            if len(solutions) >= 2:
                sol2 = solutions[1]
                recorder.add_step(
                    "🎯 Segunda solución (con -)",
                    f"{var}₂ = {sol2}",
                    f"Calculamos usando el signo - en la fórmula"
                )
                
                try:
                    decimal2 = complex(sol2.evalf())
                    if decimal2.imag == 0:
                        recorder.add_step(
                            "🔢 Decimal",
                            f"{var}₂ ≈ {decimal2.real:.6f}",
                            "Aproximación decimal de la segunda solución"
                        )
                    else:
                        recorder.add_step(
                            "🔢 Forma compleja",
                            f"{var}₂ ≈ {decimal2.real:.4f} + {decimal2.imag:.4f}i",
                            "Esta es una solución compleja (con parte imaginaria)"
                        )
                except (TypeError, ValueError, AttributeError) as e:
                    logger.warning(f"No se pudo convertir solución a decimal: {e}")
                except Exception as e:
                    logger.error(f"Error inesperado al evaluar solución: {e}")
            
            # Verificación
            if solutions and solutions[0].is_real:
                verification = expanded.subs(var, solutions[0])
                recorder.add_step(
                    "✅ Verificación",
                    f"Sustituyendo {var} = {solutions[0]} en la ecuación:\n"
                    f"{expanded.subs(var, solutions[0])} ≈ 0",
                    "Comprobamos que la solución satisface la ecuación original"
                )
        
        graph_file = self.plotter.plot_equation(left_expr, right_expr, solutions, var, 'quadratic')
        
        return {
            'solutions': solutions,
            'steps': recorder.get_steps(),
            'variable': var,
            'graph': graph_file
        }
