"""Verificador de identidades trigonométricas"""
import sympy as sp
from steps.step_recorder import StepRecorder

class IdentityVerifier:
    """Verifica y demuestra identidades trigonométricas"""
    
    def __init__(self):
        self.common_identities = {
            'pitagorica': ('sin(x)**2 + cos(x)**2', '1'),
            'tangente': ('tan(x)', 'sin(x)/cos(x)'),
            'cotangente': ('cot(x)', 'cos(x)/sin(x)'),
            'secante': ('sec(x)', '1/cos(x)'),
            'cosecante': ('csc(x)', '1/sin(x)'),
            'doble_seno': ('sin(2*x)', '2*sin(x)*cos(x)'),
            'doble_coseno': ('cos(2*x)', 'cos(x)**2 - sin(x)**2'),
        }
    
    def verify(self, left_expr, right_expr):
        """Verifica si dos expresiones son iguales"""
        recorder = StepRecorder()
        
        x = sp.Symbol('x')
        
        # Parsear expresiones
        left = sp.sympify(left_expr)
        right = sp.sympify(right_expr)
        
        recorder.add_step(
            "📝 Identidad a verificar",
            f"{left} = {right}",
            "Verificaremos si ambos lados son iguales para todo x"
        )
        
        # Simplificar ambos lados
        left_simplified = sp.trigsimp(left)
        right_simplified = sp.trigsimp(right)
        
        recorder.add_step(
            "🔄 Simplificación",
            f"Izquierda: {left} → {left_simplified}\nDerecha: {right} → {right_simplified}",
            "Simplificamos ambas expresiones usando identidades conocidas"
        )
        
        # Verificar igualdad
        difference = sp.simplify(left_simplified - right_simplified)
        
        if difference == 0:
            recorder.add_step(
                "✅ Identidad VERDADERA",
                f"{left} = {right}",
                "La diferencia es 0, por lo tanto son iguales"
            )
            
            # Demostración paso a paso
            self._show_proof(left, right, recorder)
            
            is_identity = True
        else:
            recorder.add_step(
                "❌ NO es una identidad",
                f"Diferencia: {difference} ≠ 0",
                "Las expresiones no son equivalentes"
            )
            
            # Mostrar contraejemplo
            test_val = sp.pi/4
            left_test = float(left.subs(x, test_val).evalf())
            right_test = float(right.subs(x, test_val).evalf())
            
            recorder.add_step(
                "🔍 Contraejemplo",
                f"Para x = π/4:\nIzquierda = {left_test:.6f}\nDerecha = {right_test:.6f}",
                "Los valores son diferentes"
            )
            
            is_identity = False
        
        return {
            'left': left,
            'right': right,
            'left_simplified': left_simplified,
            'right_simplified': right_simplified,
            'is_identity': is_identity,
            'steps': recorder.get_steps()
        }
    
    def _show_proof(self, left, right, recorder):
        """Muestra una demostración de la identidad"""
        x = sp.Symbol('x')
        
        # Intentar expandir/simplificar desde la izquierda
        current = left
        steps_taken = []
        
        # Aplicar identidades conocidas
        if sp.sin(x)**2 in current.atoms(sp.Pow):
            # Usar identidad pitagórica
            temp = current.rewrite(sp.cos)
            if temp != current:
                steps_taken.append(f"Aplicando sin²(x) = 1 - cos²(x): {temp}")
                current = temp
        
        # Expandir
        expanded = sp.expand_trig(current)
        if expanded != current:
            steps_taken.append(f"Expandiendo: {expanded}")
            current = expanded
        
        # Simplificar
        simplified = sp.trigsimp(current)
        if simplified != current:
            steps_taken.append(f"Simplificando: {simplified}")
            current = simplified
        
        if steps_taken:
            proof = "\n".join(f"  {i+1}. {step}" for i, step in enumerate(steps_taken))
            recorder.add_step(
                "📖 Demostración",
                proof,
                "Pasos para llegar de izquierda a derecha"
            )
    
    def show_common_identities(self):
        """Muestra identidades trigonométricas comunes"""
        identities = {
            'Pitagóricas': [
                'sin²(x) + cos²(x) = 1',
                '1 + tan²(x) = sec²(x)',
                '1 + cot²(x) = csc²(x)'
            ],
            'Cocientes': [
                'tan(x) = sin(x)/cos(x)',
                'cot(x) = cos(x)/sin(x)'
            ],
            'Recíprocas': [
                'sec(x) = 1/cos(x)',
                'csc(x) = 1/sin(x)',
                'cot(x) = 1/tan(x)'
            ],
            'Ángulo doble': [
                'sin(2x) = 2sin(x)cos(x)',
                'cos(2x) = cos²(x) - sin²(x) = 1 - 2sin²(x) = 2cos²(x) - 1',
                'tan(2x) = 2tan(x)/(1 - tan²(x))'
            ],
            'Ángulo mitad': [
                'sin(x/2) = ±√((1 - cos(x))/2)',
                'cos(x/2) = ±√((1 + cos(x))/2)',
                'tan(x/2) = sin(x)/(1 + cos(x)) = (1 - cos(x))/sin(x)'
            ],
            'Suma de ángulos': [
                'sin(a+b) = sin(a)cos(b) + cos(a)sin(b)',
                'cos(a+b) = cos(a)cos(b) - sin(a)sin(b)',
                'tan(a+b) = (tan(a) + tan(b))/(1 - tan(a)tan(b))'
            ],
            'Resta de ángulos': [
                'sin(a-b) = sin(a)cos(b) - cos(a)sin(b)',
                'cos(a-b) = cos(a)cos(b) + sin(a)sin(b)',
                'tan(a-b) = (tan(a) - tan(b))/(1 + tan(a)tan(b))'
            ],
            'Producto a suma': [
                'sin(a)sin(b) = (cos(a-b) - cos(a+b))/2',
                'cos(a)cos(b) = (cos(a-b) + cos(a+b))/2',
                'sin(a)cos(b) = (sin(a+b) + sin(a-b))/2'
            ],
            'Suma a producto': [
                'sin(a) + sin(b) = 2sin((a+b)/2)cos((a-b)/2)',
                'sin(a) - sin(b) = 2cos((a+b)/2)sin((a-b)/2)',
                'cos(a) + cos(b) = 2cos((a+b)/2)cos((a-b)/2)',
                'cos(a) - cos(b) = -2sin((a+b)/2)sin((a-b)/2)'
            ],
            'Ángulo triple': [
                'sin(3x) = 3sin(x) - 4sin³(x)',
                'cos(3x) = 4cos³(x) - 3cos(x)',
                'tan(3x) = (3tan(x) - tan³(x))/(1 - 3tan²(x))'
            ],
            'Fórmulas de reducción': [
                'sin(-x) = -sin(x)  (impar)',
                'cos(-x) = cos(x)  (par)',
                'tan(-x) = -tan(x)  (impar)'
            ],
            'Ángulos complementarios': [
                'sin(π/2 - x) = cos(x)',
                'cos(π/2 - x) = sin(x)',
                'tan(π/2 - x) = cot(x)'
            ]
        }

        return identities
