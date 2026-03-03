"""Solucionador lineal didáctico"""
import sympy as sp
from typing import Dict, Any, Set
from steps.step_recorder import StepRecorder
from graphs.plotter import EquationPlotter
from utils.logger import logger

class LinearSolver:
    def __init__(self):
        self.plotter = EquationPlotter()

    def solve(self, left_expr: sp.Expr, right_expr: sp.Expr, variables: Set[sp.Symbol]) -> Dict[str, Any]:
        recorder = StepRecorder()
        var = list(variables)[0]
        
        # Paso 1: Ecuación original
        equation = sp.Eq(left_expr, right_expr)
        recorder.add_step(
            "📝 Ecuación original",
            str(equation),
            "Esta es la ecuación lineal que vamos a resolver. Una ecuación lineal tiene la forma ax + b = c"
        )
        
        # Paso 2: Identificar términos
        left_coeffs = sp.Poly(left_expr, var).all_coeffs() if left_expr.has(var) else [0, left_expr]
        recorder.add_step(
            "🔍 Identificar términos",
            f"Lado izquierdo: {left_expr}\nLado derecho: {right_expr}",
            f"Vamos a identificar el coeficiente de {var} y los términos independientes"
        )
        
        # Paso 3: Mover todo al lado izquierdo
        expr = left_expr - right_expr
        recorder.add_step(
            "➡️ Reorganizar la ecuación",
            f"{left_expr} - ({right_expr}) = 0",
            f"Restamos el lado derecho para pasar todo al lado izquierdo. Esto nos da: {expr} = 0"
        )
        
        # Paso 4: Simplificar
        simplified = sp.simplify(expr)
        if simplified != expr:
            recorder.add_step(
                "🔄 Simplificar",
                f"{simplified} = 0",
                "Combinamos los términos semejantes (sumamos los números y los términos con la variable)"
            )
        else:
            recorder.add_step(
                "✓ Verificar",
                f"{simplified} = 0",
                "La ecuación ya está en su forma más simple"
            )
        
        # Paso 5: Identificar coeficientes a y b
        poly = sp.Poly(simplified, var)
        coeffs = poly.all_coeffs()
        
        if len(coeffs) >= 2:
            a = coeffs[0]  # coeficiente de x
            b = coeffs[1]  # término independiente
            
            recorder.add_step(
                "📊 Identificar coeficientes",
                f"a = {a} (coeficiente de {var})\nb = {b} (término independiente)",
                f"En la forma a{var} + b = 0, identificamos los valores de a y b"
            )
            
            # Paso 6: Aplicar fórmula
            recorder.add_step(
                "📐 Aplicar fórmula",
                f"{var} = -b/a = -({b})/({a})",
                f"Para despejar {var}, usamos la fórmula: {var} = -b/a"
            )
        
        # Paso 7: Calcular solución
        solutions = sp.solve(simplified, var)
        
        if solutions:
            sol = solutions[0]
            sol_simplified = sp.simplify(sol)
            
            recorder.add_step(
                "🎯 Calcular solución",
                f"{var} = {sol_simplified}",
                f"Realizamos la división y simplificamos"
            )
            
            # Si es fracción, mostrar también decimal
            if sp.denom(sol_simplified) != 1:
                decimal = float(sol.evalf(6))
                recorder.add_step(
                    "🔢 Conversión a decimal",
                    f"{var} ≈ {decimal}",
                    f"Convertimos la fracción {sol_simplified} a decimal para facilitar la interpretación"
                )
            
            # Verificación
            verification = left_expr.subs(var, sol_simplified)
            recorder.add_step(
                "✅ Verificación",
                f"Sustituyendo {var} = {sol_simplified} en la ecuación original:\n"
                f"{left_expr.subs(var, sol_simplified)} = {right_expr.subs(var, sol_simplified)}",
                "Comprobamos que la solución es correcta sustituyendo en la ecuación original"
            )
        else:
            recorder.add_step(
                "❌ Sin solución",
                "Esta ecuación no tiene solución",
                "Esto puede ocurrir cuando llegamos a una contradicción como 0 = 5"
            )
        
        graph_file = self.plotter.plot_equation(left_expr, right_expr, solutions, var, 'linear')
        
        return {
            'solutions': solutions,
            'steps': recorder.get_steps(),
            'variable': var,
            'graph': graph_file
        }
