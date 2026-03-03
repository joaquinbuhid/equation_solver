"""Solucionador diferencial"""
import sympy as sp
from steps.step_recorder import StepRecorder

class DifferentialSolver:
    def solve(self, left_expr, right_expr, variables) -> dict:
        recorder = StepRecorder()
        equation = sp.Eq(left_expr, right_expr)
        recorder.add_step("EDO", str(equation), "")
        
        try:
            solutions = sp.dsolve(equation)
            recorder.add_step("Solución", str(solutions), "")
        except:
            solutions = None
            recorder.add_step("Error", "No se pudo resolver", "")
        
        return {'solutions': solutions, 'steps': recorder.get_steps(), 'graph': None}
