"""Calculadora de operaciones con números complejos"""
import sympy as sp
from steps.step_recorder import StepRecorder
import numpy as np

class ComplexCalculator:
    """Realiza operaciones con números complejos"""

    def add(self, z1_str, z2_str):
        """Suma de números complejos"""
        recorder = StepRecorder()

        # Parsear números
        z1 = sp.sympify(z1_str.replace('i', '*I'))
        z2 = sp.sympify(z2_str.replace('i', '*I'))

        recorder.add_step(
            "📝 Números complejos",
            f"z₁ = {z1}\nz₂ = {z2}",
            "Números complejos en forma a + bi"
        )

        # Sumar
        result = z1 + z2

        recorder.add_step(
            "➕ Suma",
            f"z₁ + z₂ = ({z1}) + ({z2})\n    = {result}",
            "Sumamos las partes reales y las partes imaginarias por separado:\n"
            "(a + bi) + (c + di) = (a + c) + (b + d)i"
        )

        return {
            'result': result,
            'steps': recorder.get_steps()
        }

    def subtract(self, z1_str, z2_str):
        """Resta de números complejos"""
        recorder = StepRecorder()

        z1 = sp.sympify(z1_str.replace('i', '*I'))
        z2 = sp.sympify(z2_str.replace('i', '*I'))

        recorder.add_step(
            "📝 Números complejos",
            f"z₁ = {z1}\nz₂ = {z2}",
            "Números complejos en forma a + bi"
        )

        result = z1 - z2

        recorder.add_step(
            "➖ Resta",
            f"z₁ - z₂ = ({z1}) - ({z2})\n    = {result}",
            "Restamos las partes reales y las partes imaginarias por separado:\n"
            "(a + bi) - (c + di) = (a - c) + (b - d)i"
        )

        return {
            'result': result,
            'steps': recorder.get_steps()
        }

    def multiply(self, z1_str, z2_str):
        """Multiplicación de números complejos"""
        recorder = StepRecorder()

        z1 = sp.sympify(z1_str.replace('i', '*I'))
        z2 = sp.sympify(z2_str.replace('i', '*I'))

        recorder.add_step(
            "📝 Números complejos",
            f"z₁ = {z1}\nz₂ = {z2}",
            "Números complejos en forma a + bi"
        )

        # Multiplicar
        result = sp.expand(z1 * z2)

        recorder.add_step(
            "✖️ Multiplicación",
            f"z₁ × z₂ = ({z1}) × ({z2})\n    = {result}",
            "Multiplicamos usando la propiedad distributiva y recordando que i² = -1:\n"
            "(a + bi)(c + di) = ac + adi + bci + bdi²\n"
            "                 = ac + adi + bci - bd\n"
            "                 = (ac - bd) + (ad + bc)i"
        )

        return {
            'result': result,
            'steps': recorder.get_steps()
        }

    def divide(self, z1_str, z2_str):
        """División de números complejos"""
        recorder = StepRecorder()

        z1 = sp.sympify(z1_str.replace('i', '*I'))
        z2 = sp.sympify(z2_str.replace('i', '*I'))

        recorder.add_step(
            "📝 Números complejos",
            f"z₁ = {z1}\nz₂ = {z2}",
            "Números complejos en forma a + bi"
        )

        if z2 == 0:
            recorder.add_step(
                "❌ Error",
                "División por cero",
                "No se puede dividir por cero"
            )
            return {
                'error': 'División por cero',
                'steps': recorder.get_steps()
            }

        # Conjugado del denominador
        z2_conj = sp.conjugate(z2)

        recorder.add_step(
            "🔄 Conjugado",
            f"Conjugado de z₂ = {z2_conj}",
            "Para dividir, multiplicamos numerador y denominador por el conjugado del denominador.\n"
            "El conjugado de (a + bi) es (a - bi)"
        )

        # Multiplicar
        numerator = sp.expand(z1 * z2_conj)
        denominator = sp.expand(z2 * z2_conj)

        recorder.add_step(
            "➗ Multiplicar por conjugado",
            f"z₁ × z̄₂ = {numerator}\n"
            f"z₂ × z̄₂ = {denominator}",
            "Al multiplicar un número complejo por su conjugado, obtenemos un número real:\n"
            "(a + bi)(a - bi) = a² + b²"
        )

        # Simplificar
        result = sp.simplify(numerator / denominator)

        recorder.add_step(
            "✅ Resultado",
            f"z₁ / z₂ = {result}",
            "División completa en forma a + bi"
        )

        return {
            'result': result,
            'steps': recorder.get_steps()
        }

    def conjugate(self, z_str):
        """Conjugado de un número complejo"""
        recorder = StepRecorder()

        z = sp.sympify(z_str.replace('i', '*I'))

        recorder.add_step(
            "📝 Número complejo",
            f"z = {z}",
            "Número complejo en forma a + bi"
        )

        result = sp.conjugate(z)

        recorder.add_step(
            "🔄 Conjugado",
            f"z̄ = {result}",
            "El conjugado de z = a + bi es z̄ = a - bi\n"
            "Cambiamos el signo de la parte imaginaria"
        )

        return {
            'result': result,
            'steps': recorder.get_steps()
        }

    def modulus(self, z_str):
        """Módulo (magnitud) de un número complejo"""
        recorder = StepRecorder()

        z = sp.sympify(z_str.replace('i', '*I'))

        recorder.add_step(
            "📝 Número complejo",
            f"z = {z}",
            "Número complejo en forma a + bi"
        )

        # Calcular módulo
        result = sp.Abs(z)

        # Evaluar numéricamente
        numeric_val = complex(z.evalf()).real if z.is_real else abs(complex(z.evalf()))

        recorder.add_step(
            "📏 Módulo",
            f"|z| = {result}\n  ≈ {numeric_val:.6f}",
            "El módulo de z = a + bi es |z| = √(a² + b²)\n"
            "Representa la distancia del número al origen en el plano complejo"
        )

        return {
            'result': result,
            'numeric': numeric_val,
            'steps': recorder.get_steps()
        }

    def argument(self, z_str):
        """Argumento (ángulo) de un número complejo"""
        recorder = StepRecorder()

        z = sp.sympify(z_str.replace('i', '*I'))

        recorder.add_step(
            "📝 Número complejo",
            f"z = {z}",
            "Número complejo en forma a + bi"
        )

        # Calcular argumento
        result = sp.arg(z)

        # Evaluar numéricamente
        z_complex = complex(z.evalf())
        arg_rad = np.angle(z_complex)
        arg_deg = np.degrees(arg_rad)

        recorder.add_step(
            "📐 Argumento",
            f"arg(z) = {result}\n"
            f"      ≈ {arg_rad:.6f} rad\n"
            f"      ≈ {arg_deg:.2f}°",
            "El argumento de z = a + bi es arg(z) = arctan(b/a)\n"
            "Representa el ángulo que forma el vector z con el eje real positivo"
        )

        return {
            'result': result,
            'radians': arg_rad,
            'degrees': arg_deg,
            'steps': recorder.get_steps()
        }

    def polar_form(self, z_str):
        """Convierte a forma polar"""
        recorder = StepRecorder()

        z = sp.sympify(z_str.replace('i', '*I'))

        recorder.add_step(
            "📝 Número complejo",
            f"z = {z}",
            "Número complejo en forma rectangular (a + bi)"
        )

        # Calcular módulo y argumento
        r = sp.Abs(z)
        theta = sp.arg(z)

        # Evaluar numéricamente
        z_complex = complex(z.evalf())
        r_numeric = abs(z_complex)
        theta_rad = np.angle(z_complex)
        theta_deg = np.degrees(theta_rad)

        recorder.add_step(
            "📏 Módulo",
            f"r = |z| = {r}\n  ≈ {r_numeric:.6f}",
            "El módulo es la distancia al origen"
        )

        recorder.add_step(
            "📐 Argumento",
            f"θ = arg(z) = {theta}\n"
            f"           ≈ {theta_rad:.6f} rad\n"
            f"           ≈ {theta_deg:.2f}°",
            "El argumento es el ángulo con el eje real"
        )

        recorder.add_step(
            "🌀 Forma polar",
            f"z = r·e^(iθ)\n"
            f"  = {r_numeric:.6f}·e^(i·{theta_rad:.6f})\n"
            f"  = {r_numeric:.6f}∠{theta_deg:.2f}°",
            "Forma polar: z = r(cos(θ) + i·sin(θ)) = r·e^(iθ)\n"
            "Útil para multiplicación y potenciación"
        )

        return {
            'modulus': r,
            'argument': theta,
            'modulus_numeric': r_numeric,
            'argument_rad': theta_rad,
            'argument_deg': theta_deg,
            'steps': recorder.get_steps()
        }

    def rectangular_form(self, r_str, theta_str, unit='radians'):
        """Convierte de forma polar a rectangular"""
        recorder = StepRecorder()

        r = float(r_str)
        theta = float(theta_str)

        if unit == 'degrees':
            theta_rad = np.radians(theta)
            recorder.add_step(
                "📝 Forma polar",
                f"r = {r}\nθ = {theta}° = {theta_rad:.6f} rad",
                "Convertimos grados a radianes para los cálculos"
            )
        else:
            theta_rad = theta
            recorder.add_step(
                "📝 Forma polar",
                f"r = {r}\nθ = {theta} rad",
                "Forma polar del número complejo"
            )

        # Calcular partes real e imaginaria
        a = r * np.cos(theta_rad)
        b = r * np.sin(theta_rad)

        recorder.add_step(
            "📊 Conversión",
            f"a = r·cos(θ) = {r}·cos({theta_rad:.6f}) = {a:.6f}\n"
            f"b = r·sin(θ) = {r}·sin({theta_rad:.6f}) = {b:.6f}",
            "Fórmulas de conversión:\n"
            "a = r·cos(θ)  (parte real)\n"
            "b = r·sin(θ)  (parte imaginaria)"
        )

        # Formato bonito
        if b >= 0:
            result_str = f"{a:.6f} + {b:.6f}i"
        else:
            result_str = f"{a:.6f} - {abs(b):.6f}i"

        recorder.add_step(
            "✅ Forma rectangular",
            f"z = {result_str}",
            "Número complejo en forma a + bi"
        )

        return {
            'real': a,
            'imaginary': b,
            'result_str': result_str,
            'steps': recorder.get_steps()
        }

    def power(self, z_str, n):
        """Potencia de un número complejo"""
        recorder = StepRecorder()

        z = sp.sympify(z_str.replace('i', '*I'))
        n = int(n)

        recorder.add_step(
            "📝 Número complejo y exponente",
            f"z = {z}\nn = {n}",
            f"Calcularemos z^{n}"
        )

        # Calcular potencia
        result = sp.expand(z ** n)

        recorder.add_step(
            "⚡ Potencia",
            f"z^{n} = {result}",
            f"Elevamos el número complejo a la potencia {n}\n"
            "Usando la fórmula de De Moivre: (r·e^(iθ))^n = r^n·e^(i·n·θ)"
        )

        return {
            'result': result,
            'steps': recorder.get_steps()
        }

    def roots(self, z_str, n):
        """Raíces n-ésimas de un número complejo"""
        recorder = StepRecorder()

        z = sp.sympify(z_str.replace('i', '*I'))
        n = int(n)

        recorder.add_step(
            "📝 Número complejo y raíz",
            f"z = {z}\nn = {n}",
            f"Calcularemos las {n} raíces {n}-ésimas de z"
        )

        # Calcular forma polar
        z_complex = complex(z.evalf())
        r = abs(z_complex)
        theta = np.angle(z_complex)

        recorder.add_step(
            "🌀 Forma polar",
            f"z = {r:.6f}·e^(i·{theta:.6f})",
            "Convertimos a forma polar para facilitar el cálculo de raíces"
        )

        # Calcular raíces
        roots = []
        for k in range(n):
            r_k = r ** (1/n)
            theta_k = (theta + 2 * np.pi * k) / n

            a_k = r_k * np.cos(theta_k)
            b_k = r_k * np.sin(theta_k)

            root_k = complex(a_k, b_k)
            roots.append(root_k)

            if b_k >= 0:
                root_str = f"{a_k:.6f} + {b_k:.6f}i"
            else:
                root_str = f"{a_k:.6f} - {abs(b_k):.6f}i"

            recorder.add_step(
                f"🌿 Raíz {k+1}",
                f"w_{k} = {root_str}\n"
                f"     = {r_k:.6f}·e^(i·{theta_k:.6f})\n"
                f"     = {r_k:.6f}∠{np.degrees(theta_k):.2f}°",
                f"Raíz número {k+1} de {n}"
            )

        recorder.add_step(
            "💡 Nota",
            f"Las {n} raíces están uniformemente distribuidas",
            f"Las {n} raíces {n}-ésimas forman un polígono regular de {n} lados\n"
            f"en el círculo de radio {r**(1/n):.6f} en el plano complejo"
        )

        return {
            'roots': roots,
            'steps': recorder.get_steps()
        }
