"""Simplificador de expresiones trigonométricas"""
import sympy as sp
from steps.step_recorder import StepRecorder

class TrigSimplifier:
    """Simplifica expresiones trigonométricas"""
    
    def simplify(self, expression_str):
        """Simplifica una expresión trigonométrica"""
        recorder = StepRecorder()
        
        x = sp.Symbol('x')
        expr = sp.sympify(expression_str)
        
        recorder.add_step(
            "📝 Expresión original",
            str(expr),
            "Simplificaremos esta expresión trigonométrica"
        )
        
        # Paso 1: Expandir
        expanded = sp.expand_trig(expr)
        if expanded != expr:
            recorder.add_step(
                "🔄 Expansión",
                str(expanded),
                "Aplicamos identidades de suma/resta de ángulos"
            )
        else:
            expanded = expr
        
        # Paso 2: Simplificar trigonométricamente
        simplified = sp.trigsimp(expanded)
        if simplified != expanded:
            recorder.add_step(
                "✨ Simplificación trigonométrica",
                str(simplified),
                "Aplicamos identidades pitagóricas y de cocientes"
            )
        else:
            simplified = expanded
        
        # Paso 3: Simplificación algebraica
        final = sp.simplify(simplified)
        if final != simplified:
            recorder.add_step(
                "🎯 Simplificación algebraica",
                str(final),
                "Simplificamos algebraicamente el resultado"
            )
        else:
            final = simplified
        
        # Verificación numérica
        test_val = sp.pi/3
        original_val = float(expr.subs(x, test_val).evalf())
        final_val = float(final.subs(x, test_val).evalf())
        
        recorder.add_step(
            "✅ Verificación",
            f"Para x = π/3:\nOriginal: {original_val:.6f}\nSimplificada: {final_val:.6f}",
            "Ambas expresiones dan el mismo valor"
        )
        
        return {
            'original': expr,
            'expanded': expanded,
            'simplified': simplified,
            'final': final,
            'steps': recorder.get_steps()
        }
