"""Solucionador de sistemas"""
import sympy as sp
from steps.step_recorder import StepRecorder

class SystemSolver:
    def solve(self, equations, variables) -> dict:
        recorder = StepRecorder()
        recorder.add_step("Sistema", str(equations), "")
        
        solutions = sp.solve(equations, variables)
        
        if isinstance(solutions, dict):
            for var, val in solutions.items():
                recorder.add_step(f"{var}", f"{var} = {val}", "")
        
        return {'solutions': solutions, 'steps': recorder.get_steps(), 'graph': None}
