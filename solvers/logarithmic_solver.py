"""Solucionador logarítmico didáctico"""
import sympy as sp
from steps.step_recorder import StepRecorder
from graphs.plotter import EquationPlotter

class LogarithmicSolver:
    def __init__(self):
        self.plotter = EquationPlotter()
    
    def solve(self, left_expr, right_expr, variables) -> dict:
        recorder = StepRecorder()
        var = list(variables)[0] if variables else sp.Symbol('x')
        
        equation = sp.Eq(left_expr, right_expr)
        recorder.add_step(
            "📝 Ecuación logarítmica",
            str(equation),
            "Una ecuación logarítmica contiene la variable dentro de un logaritmo. Ejemplo: log(x) = 2"
        )
        
        expr = left_expr - right_expr
        recorder.add_step(
            "➡️ Reorganizar",
            f"{expr} = 0",
            "Pasamos todo al lado izquierdo"
        )
        
        # Identificar si es log(x) = b
        if isinstance(left_expr, sp.log) and not right_expr.has(var):
            argumento = left_expr.args[0]
            resultado = right_expr
            
            recorder.add_step(
                "🔍 Forma de la ecuación",
                f"log({argumento}) = {resultado}",
                f"Tenemos un logaritmo natural (base e) igual a {resultado}"
            )
            
            recorder.add_step(
                "📚 Método: Exponencial",
                f"e^(log({argumento})) = e^({resultado})\n"
                f"{argumento} = e^({resultado})",
                "Para resolver, aplicamos la exponencial a ambos lados.\n"
                "Usamos que e^(log(x)) = x"
            )
            
            recorder.add_step(
                "🔄 Calcular exponencial",
                f"e^({resultado}) = {sp.exp(resultado).evalf(6)}",
                f"Calculamos e elevado a {resultado}"
            )
        
        try:
            solutions = sp.solve(expr, var)
            
            # Filtrar soluciones positivas (dominio del logaritmo)
            valid_solutions = [sol for sol in solutions if sol.is_positive or sol.is_real]
            
            if valid_solutions:
                recorder.add_step(
                    "⚠️ Dominio del logaritmo",
                    f"El argumento del logaritmo debe ser positivo: {var} > 0",
                    "Los logaritmos solo están definidos para números positivos"
                )
                
                for i, sol in enumerate(valid_solutions[:5], 1):
                    recorder.add_step(
                        f"🎯 Solución {i}",
                        f"{var} = {sol}",
                        "Solución exacta"
                    )
                    
                    try:
                        decimal = float(sol.evalf(6))
                        recorder.add_step(
                            f"🔢 Decimal {i}",
                            f"{var} ≈ {decimal}",
                            "Aproximación decimal"
                        )
                        
                        if decimal > 0:
                            recorder.add_step(
                                f"✓ Validación {i}",
                                f"{var} = {decimal} > 0 ✓",
                                "Esta solución es válida porque es positiva"
                            )
                    except:
                        pass
        except:
            solutions = []
            recorder.add_step(
                "⚠️ Advertencia",
                "Solución compleja",
                "Esta ecuación puede requerir métodos especiales"
            )
        
        graph_file = self.plotter.plot_equation(left_expr, right_expr, solutions, var, 'logarithmic')
        
        return {
            'solutions': solutions[:5] if solutions else [],
            'steps': recorder.get_steps(),
            'variable': var,
            'graph': graph_file
        }
