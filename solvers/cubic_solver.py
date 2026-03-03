"""Solucionador cúbico didáctico"""
import sympy as sp
from steps.step_recorder import StepRecorder
from graphs.plotter import EquationPlotter

class CubicSolver:
    def __init__(self):
        self.plotter = EquationPlotter()
    
    def solve(self, left_expr, right_expr, variables) -> dict:
        recorder = StepRecorder()
        var = list(variables)[0]
        
        equation = sp.Eq(left_expr, right_expr)
        recorder.add_step(
            "📝 Ecuación cúbica",
            str(equation),
            "Una ecuación cúbica tiene la forma ax³ + bx² + cx + d = 0, donde a ≠ 0"
        )
        
        expr = left_expr - right_expr
        expanded = sp.expand(expr)
        recorder.add_step(
            "➡️ Forma estándar",
            f"{expanded} = 0",
            "Expandimos y llevamos todo al lado izquierdo"
        )
        
        poly = sp.Poly(expanded, var)
        coeffs = poly.all_coeffs()
        
        if len(coeffs) >= 4:
            a, b, c, d = coeffs[0], coeffs[1], coeffs[2], coeffs[3]
            recorder.add_step(
                "🔍 Coeficientes",
                f"a = {a} (coef. de {var}³)\n"
                f"b = {b} (coef. de {var}²)\n"
                f"c = {c} (coef. de {var})\n"
                f"d = {d} (término indep.)",
                f"Identificamos los coeficientes en la forma a{var}³ + b{var}² + c{var} + d = 0"
            )
        
        recorder.add_step(
            "📚 Método de solución",
            "Fórmula de Cardano o métodos numéricos",
            "Las ecuaciones cúbicas pueden resolverse con la fórmula de Cardano,\n"
            "pero usualmente es más práctico usar métodos computacionales"
        )
        
        solutions = sp.solve(expanded, var)
        
        recorder.add_step(
            "🎓 Información",
            f"Una ecuación cúbica puede tener:\n"
            f"• 3 soluciones reales diferentes\n"
            f"• 1 solución real y 2 complejas conjugadas\n"
            f"• 3 soluciones reales (algunas repetidas)",
            f"Esta ecuación tiene {len(solutions)} solución(es)"
        )
        
        for i, sol in enumerate(solutions, 1):
            recorder.add_step(
                f"🎯 Solución {i}",
                f"{var} = {sol}",
                "Solución exacta"
            )
            
            try:
                decimal = complex(sol.evalf())
                if decimal.imag == 0:
                    recorder.add_step(
                        f"🔢 Decimal {i}",
                        f"{var} ≈ {decimal.real:.6f}",
                        "Aproximación decimal (solución real)"
                    )
                else:
                    recorder.add_step(
                        f"🔢 Compleja {i}",
                        f"{var} ≈ {decimal.real:.4f} + {decimal.imag:.4f}i",
                        "Solución compleja (no cruza el eje X en este punto)"
                    )
            except:
                pass
        
        graph_file = self.plotter.plot_equation(left_expr, right_expr, solutions, var, 'cubic')
        
        return {
            'solutions': solutions,
            'steps': recorder.get_steps(),
            'variable': var,
            'graph': graph_file
        }
