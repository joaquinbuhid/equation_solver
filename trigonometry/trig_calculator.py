"""Calculadora trigonométrica con explicaciones paso a paso"""
import sympy as sp
import numpy as np
from steps.step_recorder import StepRecorder

class TrigCalculator:
    """Calcula valores trigonométricos con explicación"""
    
    def __init__(self):
        self.notable_angles = {
            0: (0, 1, 0),
            30: (sp.Rational(1,2), sp.sqrt(3)/2, sp.sqrt(3)/3),
            45: (sp.sqrt(2)/2, sp.sqrt(2)/2, 1),
            60: (sp.sqrt(3)/2, sp.Rational(1,2), sp.sqrt(3)),
            90: (1, 0, sp.oo)
        }
    
    def calculate(self, function, angle, unit='degrees'):
        """Calcula función trigonométrica con pasos"""
        recorder = StepRecorder()
        
        # Paso 1: Entrada
        recorder.add_step(
            "📝 Función a calcular",
            f"{function}({angle}{'' if unit == 'radians' else '°'})",
            f"Calcularemos el {function} de {angle} {unit}"
        )
        
        # Convertir a radianes si es necesario
        if unit == 'degrees':
            angle_rad = np.radians(angle)
            angle_clean = angle % 360
            
            recorder.add_step(
                "🔄 Conversión a radianes",
                f"{angle}° = {angle}° × (π/180°) = {angle_rad:.6f} rad",
                "Las funciones trigonométricas trabajan en radianes"
            )
            
            # Verificar si es ángulo notable
            if angle_clean in self.notable_angles:
                sin_val, cos_val, tan_val = self.notable_angles[angle_clean]
                
                recorder.add_step(
                    "✨ Ángulo notable detectado",
                    f"{angle_clean}° es un ángulo notable (0°, 30°, 45°, 60°, 90°)",
                    "Podemos dar el valor exacto sin aproximaciones"
                )
                
                # Valor exacto
                if function == 'sin':
                    exact = sin_val
                elif function == 'cos':
                    exact = cos_val
                elif function == 'tan':
                    exact = tan_val
                
                recorder.add_step(
                    "📐 Valor exacto",
                    f"{function}({angle_clean}°) = {exact}",
                    "Este es el valor matemático exacto"
                )
                
                # Valor numérico
                if exact != sp.oo:
                    numeric = float(exact.evalf())
                    recorder.add_step(
                        "🔢 Valor numérico",
                        f"≈ {numeric:.6f}",
                        "Aproximación decimal"
                    )
                else:
                    numeric = np.inf
                    recorder.add_step(
                        "⚠️ Valor indefinido",
                        "tan(90°) = ∞",
                        "La tangente de 90° no está definida"
                    )
                
                return {
                    'function': function,
                    'angle': angle,
                    'unit': unit,
                    'angle_rad': angle_rad,
                    'exact': exact,
                    'numeric': numeric,
                    'steps': recorder.get_steps(),
                    'notable': True
                }
        else:
            angle_rad = angle
            angle_clean = None
        
        # Calcular valor
        if function == 'sin':
            value = np.sin(angle_rad)
            formula = "sin(θ) = opuesto/hipotenusa"
        elif function == 'cos':
            value = np.cos(angle_rad)
            formula = "cos(θ) = adyacente/hipotenusa"
        elif function == 'tan':
            value = np.tan(angle_rad)
            formula = "tan(θ) = opuesto/adyacente = sin(θ)/cos(θ)"
        elif function == 'cot':
            value = 1/np.tan(angle_rad)
            formula = "cot(θ) = 1/tan(θ) = adyacente/opuesto"
        elif function == 'sec':
            value = 1/np.cos(angle_rad)
            formula = "sec(θ) = 1/cos(θ) = hipotenusa/adyacente"
        elif function == 'csc':
            value = 1/np.sin(angle_rad)
            formula = "csc(θ) = 1/sin(θ) = hipotenusa/opuesto"
        
        recorder.add_step(
            "📚 Definición",
            formula,
            "Definición geométrica de la función"
        )
        
        recorder.add_step(
            "🎯 Resultado",
            f"{function}({angle}{'' if unit == 'radians' else '°'}) = {value:.6f}",
            "Valor calculado"
        )
        
        return {
            'function': function,
            'angle': angle,
            'unit': unit,
            'angle_rad': angle_rad,
            'exact': None,
            'numeric': value,
            'steps': recorder.get_steps(),
            'notable': False
        }
    
    def get_triangle_values(self, angle):
        """Obtiene sin, cos, tan de un ángulo"""
        recorder = StepRecorder()
        
        angle_rad = np.radians(angle)
        
        recorder.add_step(
            "📐 Triángulo rectángulo",
            f"Ángulo: {angle}°",
            "Calcularemos las tres razones principales"
        )
        
        sin_val = np.sin(angle_rad)
        cos_val = np.cos(angle_rad)
        tan_val = np.tan(angle_rad)
        
        recorder.add_step(
            "🎯 Razones trigonométricas",
            f"sin({angle}°) = {sin_val:.6f}\ncos({angle}°) = {cos_val:.6f}\ntan({angle}°) = {tan_val:.6f}",
            "Las tres razones fundamentales"
        )
        
        recorder.add_step(
            "✅ Verificación: Identidad pitagórica",
            f"sin²({angle}°) + cos²({angle}°) = {sin_val**2:.6f} + {cos_val**2:.6f} = {sin_val**2 + cos_val**2:.6f} ≈ 1",
            "Siempre se cumple: sin²(θ) + cos²(θ) = 1"
        )
        
        return {
            'angle': angle,
            'sin': sin_val,
            'cos': cos_val,
            'tan': tan_val,
            'steps': recorder.get_steps()
        }
