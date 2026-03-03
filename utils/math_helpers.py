"""Utilidades matemáticas"""
import sympy as sp

class MathHelpers:
    @staticmethod
    def simplify_solution(expr):
        return sp.simplify(expr)
    
    @staticmethod
    def evaluate_numeric(expr, precision=5):
        try:
            return float(expr.evalf(precision))
        except:
            return expr
