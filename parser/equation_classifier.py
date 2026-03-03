"""Clasificador mejorado para ecuaciones mixtas"""
import sympy as sp
from sympy import Poly

class EquationClassifier:
    TYPES = {
        'LINEAR': 'linear',
        'QUADRATIC': 'quadratic',
        'CUBIC': 'cubic',
        'POLYNOMIAL': 'polynomial',
        'EXPONENTIAL': 'exponential',
        'LOGARITHMIC': 'logarithmic',
        'TRIGONOMETRIC': 'trigonometric',
        'RATIONAL': 'rational',
        'NONLINEAR': 'nonlinear',
        'COMPLEX': 'complex'
    }
    
    def classify(self, left_expr, right_expr, variables) -> str:
        """Clasifica ecuaciones, incluyendo mixtas"""
        if len(variables) == 0:
            return self.TYPES['LINEAR']
        
        expr = left_expr - right_expr
        var = list(variables)[0]
        
        # Prioridad a funciones trigonométricas (incluso en ecuaciones mixtas)
        if self._has_trig(expr):
            return self.TYPES['TRIGONOMETRIC']
        
        if self._has_log(expr):
            return self.TYPES['LOGARITHMIC']
        
        if self._has_exp(expr):
            return self.TYPES['EXPONENTIAL']
        
        # Intentar clasificar como polinomio
        try:
            poly = Poly(expr, var)
            deg = poly.degree()
            
            if deg == 1:
                return self.TYPES['LINEAR']
            elif deg == 2:
                return self.TYPES['QUADRATIC']
            elif deg == 3:
                return self.TYPES['CUBIC']
            elif deg > 3:
                return self.TYPES['POLYNOMIAL']
        except:
            pass
        
        return self.TYPES['NONLINEAR']
    
    def _has_trig(self, expr):
        """Detecta funciones trigonométricas"""
        trig_funcs = (sp.sin, sp.cos, sp.tan, sp.cot, sp.sec, sp.csc, 
                      sp.asin, sp.acos, sp.atan)
        return any(isinstance(arg, trig_funcs) for arg in sp.preorder_traversal(expr))
    
    def _has_log(self, expr):
        """Detecta logaritmos"""
        return any(isinstance(arg, (sp.log, sp.ln)) for arg in sp.preorder_traversal(expr))
    
    def _has_exp(self, expr):
        """Detecta exponenciales"""
        # Buscar exp(x) o a^x donde x es la variable
        for arg in sp.preorder_traversal(expr):
            if isinstance(arg, sp.exp):
                return True
            if isinstance(arg, sp.Pow):
                # Verificar si el exponente contiene la variable
                if arg.exp.has(*expr.free_symbols):
                    return True
        return False

    def needs_complex_solver(self, left_expr, right_expr, variables) -> bool:
        """Determina si una ecuación necesita el solver complejo"""
        if len(variables) == 0:
            return False

        expr = left_expr - right_expr
        var = list(variables)[0]

        # Verificar si hay número imaginario I explícito
        if sp.I in expr.atoms():
            return True

        # Para polinomios, verificar el discriminante
        try:
            poly = Poly(expr, var)
            deg = poly.degree()

            if deg == 2:
                # Ecuación cuadrática: ax² + bx + c = 0
                coeffs = poly.all_coeffs()
                if len(coeffs) >= 3:
                    a, b, c = coeffs[0], coeffs[1], coeffs[2]
                    discriminant = b**2 - 4*a*c

                    # Si el discriminante es negativo, tiene soluciones complejas
                    try:
                        if float(discriminant.evalf()) < 0:
                            return True
                    except:
                        pass

            # Para cúbicas y superiores, intentar resolver y verificar
            elif deg >= 3:
                # Esto es costoso, pero más preciso
                try:
                    solutions = sp.solve(expr, var)
                    for sol in solutions:
                        if sp.I in sol.atoms():
                            return True
                        try:
                            val = complex(sol.evalf())
                            if abs(val.imag) > 1e-10:
                                return True
                        except:
                            pass
                except:
                    pass

        except:
            pass

        # Para ecuaciones no polinómicas, intentar resolver rápidamente
        try:
            solutions = sp.solve(expr, var, quick=True, simplify=False)
            if solutions:
                for sol in solutions[:3]:  # Solo verificar las primeras 3
                    if sp.I in sol.atoms():
                        return True
                    try:
                        val = complex(sol.evalf())
                        if abs(val.imag) > 1e-10:
                            return True
                    except:
                        pass
        except:
            pass

        return False
