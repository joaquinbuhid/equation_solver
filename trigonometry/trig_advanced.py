"""Funciones trigonométricas avanzadas e hiperbólicas"""
import sympy as sp
import numpy as np
from steps.step_recorder import StepRecorder

class AdvancedTrigCalculator:
    """Calculadora de funciones trigonométricas avanzadas"""

    def __init__(self):
        pass

    def calculate_hyperbolic(self, function, x):
        """Calcula funciones hiperbólicas"""
        recorder = StepRecorder()

        x_val = float(x)

        recorder.add_step(
            "📝 Función hiperbólica",
            f"{function}({x})",
            f"Las funciones hiperbólicas son análogas a las trigonométricas\n"
            f"pero están definidas usando la función exponencial"
        )

        if function == 'sinh':
            value = np.sinh(x_val)
            formula = "sinh(x) = (e^x - e^(-x))/2"
            explanation = "Seno hiperbólico: representa la componente y de un punto en una hipérbola"
        elif function == 'cosh':
            value = np.cosh(x_val)
            formula = "cosh(x) = (e^x + e^(-x))/2"
            explanation = "Coseno hiperbólico: representa la componente x de un punto en una hipérbola"
        elif function == 'tanh':
            value = np.tanh(x_val)
            formula = "tanh(x) = sinh(x)/cosh(x) = (e^x - e^(-x))/(e^x + e^(-x))"
            explanation = "Tangente hiperbólica: cociente entre sinh y cosh"
        elif function == 'coth':
            value = 1/np.tanh(x_val)
            formula = "coth(x) = cosh(x)/sinh(x) = (e^x + e^(-x))/(e^x - e^(-x))"
            explanation = "Cotangente hiperbólica: recíproca de tanh"
        elif function == 'sech':
            value = 1/np.cosh(x_val)
            formula = "sech(x) = 1/cosh(x) = 2/(e^x + e^(-x))"
            explanation = "Secante hiperbólica: recíproca de cosh"
        elif function == 'csch':
            value = 1/np.sinh(x_val)
            formula = "csch(x) = 1/sinh(x) = 2/(e^x - e^(-x))"
            explanation = "Cosecante hiperbólica: recíproca de sinh"
        else:
            raise ValueError(f"Función {function} no reconocida")

        recorder.add_step(
            "📐 Definición",
            formula,
            explanation
        )

        # Calcular usando exponenciales
        exp_x = np.exp(x_val)
        exp_neg_x = np.exp(-x_val)

        if function in ['sinh', 'cosh', 'tanh']:
            if function == 'sinh':
                exp_form = f"sinh({x}) = (e^{x} - e^(-{x}))/2\n        = ({exp_x:.6f} - {exp_neg_x:.6f})/2"
            elif function == 'cosh':
                exp_form = f"cosh({x}) = (e^{x} + e^(-{x}))/2\n        = ({exp_x:.6f} + {exp_neg_x:.6f})/2"
            else:
                exp_form = f"tanh({x}) = (e^{x} - e^(-{x}))/(e^{x} + e^(-{x}))\n        = ({exp_x:.6f} - {exp_neg_x:.6f})/({exp_x:.6f} + {exp_neg_x:.6f})"

            recorder.add_step(
                "🔢 Cálculo",
                exp_form,
                "Calculamos usando la exponencial"
            )

        recorder.add_step(
            "✅ Resultado",
            f"{function}({x}) = {value:.6f}",
            "Valor calculado"
        )

        return {
            'function': function,
            'x': x_val,
            'value': value,
            'steps': recorder.get_steps()
        }

    def calculate_inverse_trig(self, function, value):
        """Calcula funciones trigonométricas inversas"""
        recorder = StepRecorder()

        val = float(value)

        recorder.add_step(
            "📝 Función inversa",
            f"{function}({value})",
            f"Las funciones inversas devuelven el ángulo que produce el valor dado"
        )

        if function == 'arcsin' or function == 'asin':
            if abs(val) > 1:
                raise ValueError("arcsin solo está definido para valores en [-1, 1]")
            result_rad = np.arcsin(val)
            result_deg = np.degrees(result_rad)
            formula = "arcsin(x): ángulo cuyo seno es x"
            domain = "Dominio: [-1, 1]"
            range_str = "Rango: [-π/2, π/2] o [-90°, 90°]"

        elif function == 'arccos' or function == 'acos':
            if abs(val) > 1:
                raise ValueError("arccos solo está definido para valores en [-1, 1]")
            result_rad = np.arccos(val)
            result_deg = np.degrees(result_rad)
            formula = "arccos(x): ángulo cuyo coseno es x"
            domain = "Dominio: [-1, 1]"
            range_str = "Rango: [0, π] o [0°, 180°]"

        elif function == 'arctan' or function == 'atan':
            result_rad = np.arctan(val)
            result_deg = np.degrees(result_rad)
            formula = "arctan(x): ángulo cuya tangente es x"
            domain = "Dominio: ℝ (todos los reales)"
            range_str = "Rango: (-π/2, π/2) o (-90°, 90°)"

        elif function == 'arccot' or function == 'acot':
            result_rad = np.arctan(1/val) if val != 0 else np.pi/2
            result_deg = np.degrees(result_rad)
            formula = "arccot(x): ángulo cuya cotangente es x"
            domain = "Dominio: ℝ"
            range_str = "Rango: (0, π) o (0°, 180°)"

        elif function == 'arcsec' or function == 'asec':
            if abs(val) < 1:
                raise ValueError("arcsec solo está definido para |x| ≥ 1")
            result_rad = np.arccos(1/val)
            result_deg = np.degrees(result_rad)
            formula = "arcsec(x): ángulo cuya secante es x"
            domain = "Dominio: (-∞, -1] ∪ [1, ∞)"
            range_str = "Rango: [0, π] - {π/2}"

        elif function == 'arccsc' or function == 'acsc':
            if abs(val) < 1:
                raise ValueError("arccsc solo está definido para |x| ≥ 1")
            result_rad = np.arcsin(1/val)
            result_deg = np.degrees(result_rad)
            formula = "arccsc(x): ángulo cuya cosecante es x"
            domain = "Dominio: (-∞, -1] ∪ [1, ∞)"
            range_str = "Rango: [-π/2, π/2] - {0}"

        else:
            raise ValueError(f"Función {function} no reconocida")

        recorder.add_step(
            "📐 Definición",
            f"{formula}\n{domain}\n{range_str}",
            "Propiedades de la función inversa"
        )

        recorder.add_step(
            "✅ Resultado",
            f"{function}({value}) = {result_rad:.6f} rad ≈ {result_deg:.2f}°",
            "Ángulo en radianes y grados"
        )

        # Verificación
        if function in ['arcsin', 'asin']:
            check = np.sin(result_rad)
            check_func = 'sin'
        elif function in ['arccos', 'acos']:
            check = np.cos(result_rad)
            check_func = 'cos'
        elif function in ['arctan', 'atan']:
            check = np.tan(result_rad)
            check_func = 'tan'
        else:
            check = None
            check_func = None

        if check is not None:
            recorder.add_step(
                "✓ Verificación",
                f"{check_func}({result_deg:.2f}°) = {check:.6f} ≈ {val}",
                "Comprobamos que el resultado es correcto"
            )

        return {
            'function': function,
            'value': val,
            'result_rad': result_rad,
            'result_deg': result_deg,
            'steps': recorder.get_steps()
        }

    def calculate_inverse_hyperbolic(self, function, value):
        """Calcula funciones hiperbólicas inversas"""
        recorder = StepRecorder()

        val = float(value)

        recorder.add_step(
            "📝 Función hiperbólica inversa",
            f"{function}({value})",
            "Las funciones hiperbólicas inversas devuelven el valor x\n"
            "tal que la función hiperbólica aplicada a x da el valor especificado"
        )

        if function == 'arsinh' or function == 'asinh':
            result = np.arcsinh(val)
            formula = "arsinh(x) = ln(x + √(x² + 1))"
            domain = "Dominio: ℝ"

        elif function == 'arcosh' or function == 'acosh':
            if val < 1:
                raise ValueError("arcosh solo está definido para x ≥ 1")
            result = np.arccosh(val)
            formula = "arcosh(x) = ln(x + √(x² - 1))"
            domain = "Dominio: [1, ∞)"

        elif function == 'artanh' or function == 'atanh':
            if abs(val) >= 1:
                raise ValueError("artanh solo está definido para |x| < 1")
            result = np.arctanh(val)
            formula = "artanh(x) = (1/2)ln((1+x)/(1-x))"
            domain = "Dominio: (-1, 1)"

        else:
            raise ValueError(f"Función {function} no reconocida")

        recorder.add_step(
            "📐 Definición",
            f"{formula}\n{domain}",
            "Fórmula logarítmica de la función inversa"
        )

        recorder.add_step(
            "✅ Resultado",
            f"{function}({value}) = {result:.6f}",
            "Valor calculado"
        )

        return {
            'function': function,
            'value': val,
            'result': result,
            'steps': recorder.get_steps()
        }

    def show_hyperbolic_identities(self):
        """Muestra identidades hiperbólicas"""
        identities = {
            'Definiciones': [
                'sinh(x) = (e^x - e^(-x))/2',
                'cosh(x) = (e^x + e^(-x))/2',
                'tanh(x) = sinh(x)/cosh(x)',
                'coth(x) = cosh(x)/sinh(x)',
                'sech(x) = 1/cosh(x)',
                'csch(x) = 1/sinh(x)'
            ],
            'Identidad fundamental': [
                'cosh²(x) - sinh²(x) = 1',
                '1 - tanh²(x) = sech²(x)',
                'coth²(x) - 1 = csch²(x)'
            ],
            'Paridad': [
                'sinh(-x) = -sinh(x)  (impar)',
                'cosh(-x) = cosh(x)  (par)',
                'tanh(-x) = -tanh(x)  (impar)'
            ],
            'Suma': [
                'sinh(x+y) = sinh(x)cosh(y) + cosh(x)sinh(y)',
                'cosh(x+y) = cosh(x)cosh(y) + sinh(x)sinh(y)',
                'tanh(x+y) = (tanh(x) + tanh(y))/(1 + tanh(x)tanh(y))'
            ],
            'Ángulo doble': [
                'sinh(2x) = 2sinh(x)cosh(x)',
                'cosh(2x) = cosh²(x) + sinh²(x) = 2cosh²(x) - 1 = 1 + 2sinh²(x)',
                'tanh(2x) = 2tanh(x)/(1 + tanh²(x))'
            ],
            'Relación con trigonométricas': [
                'sinh(ix) = i·sin(x)',
                'cosh(ix) = cos(x)',
                'tanh(ix) = i·tan(x)',
                'sin(ix) = i·sinh(x)',
                'cos(ix) = cosh(x)'
            ]
        }

        return identities
