"""Solucionador polynomial"""
import sympy as sp
from steps.step_recorder import StepRecorder
from graphs.plotter import EquationPlotter

class PolynomialSolver:
    def __init__(self):
        self.plotter = EquationPlotter()
    
    def solve(self, left_expr, right_expr, variables) -> dict:
        recorder = StepRecorder()
        var = list(variables)[0] if variables else sp.Symbol('x')
        
        equation = sp.Eq(left_expr, right_expr)
        recorder.add_step("Ecuación", str(equation), "A resolver")
        
        expr = left_expr - right_expr
        recorder.add_step("Reorganizar", f"{expr} = 0", "Forma estándar")
        
        try:
            solutions = sp.solve(expr, var)
            
            for i, sol in enumerate(solutions[:10], 1):
                recorder.add_step(f"Sol {i}", f"{var} = {sol}", "")
                try:
                    decimal = float(sol.evalf(4))
                    recorder.add_step(f"Dec {i}", f"{var} ≈ {decimal}", "")
                except:
                    pass
        except:
            solutions = []
            recorder.add_step("Advertencia", "Solución compleja", "Puede requerir métodos numéricos")
        
        graph_file = self.plotter.plot_equation(left_expr, right_expr, solutions, var, 'polynomial')
        
        return {
            'solutions': solutions[:10] if solutions else [],
            'steps': recorder.get_steps(),
            'variable': var,
            'graph': graph_file
        }
