"""Conversor matemático didáctico"""
import sympy as sp
import math

class MathConverter:
    """Conversiones matemáticas con explicaciones"""
    
    @staticmethod
    def fraction_to_decimal(fraction, precision=6):
        """
        Convierte fracción a decimal con explicación
        
        Args:
            fraction: Expresión de sympy
            precision: Decimales a mostrar
            
        Returns:
            dict con 'value', 'explanation', 'steps'
        """
        steps = []
        
        # Verificar si es fracción
        if sp.denom(fraction) != 1:
            numerator = sp.numer(fraction)
            denominator = sp.denom(fraction)
            
            steps.append({
                'title': '🔢 Identificar fracción',
                'content': f'{numerator}/{denominator}',
                'explanation': f'Tenemos el numerador {numerator} y el denominador {denominator}'
            })
            
            # Proceso de división
            steps.append({
                'title': '➗ División',
                'content': f'{numerator} ÷ {denominator}',
                'explanation': 'Para convertir a decimal, dividimos el numerador entre el denominador'
            })
            
            # Resultado
            decimal_value = float(fraction.evalf(precision))
            steps.append({
                'title': '✅ Resultado decimal',
                'content': f'{decimal_value:.{precision}f}',
                'explanation': f'{numerator}/{denominator} = {decimal_value:.{precision}f}'
            })
            
            return {
                'value': decimal_value,
                'steps': steps,
                'original': f'{numerator}/{denominator}',
                'decimal': decimal_value
            }
        else:
            return {
                'value': float(fraction),
                'steps': [],
                'original': str(fraction),
                'decimal': float(fraction)
            }
    
    @staticmethod
    def radians_to_degrees(radians):
        """
        Convierte radianes a grados con explicación
        
        Args:
            radians: Valor en radianes (puede contener π)
            
        Returns:
            dict con pasos de conversión
        """
        steps = []
        
        # Valor original
        steps.append({
            'title': '📐 Valor en radianes',
            'content': str(radians),
            'explanation': 'Los ángulos en matemáticas se expresan en radianes por defecto'
        })
        
        # Explicar la relación π radianes = 180°
        steps.append({
            'title': '🎓 Conversión radianes → grados',
            'content': 'π radianes = 180°',
            'explanation': 'Recordatorio: Un giro completo son 2π radianes = 360°'
        })
        
        # Fórmula de conversión
        steps.append({
            'title': '📚 Fórmula',
            'content': 'grados = radianes × (180/π)',
            'explanation': 'Multiplicamos por 180/π para convertir radianes a grados'
        })
        
        # Calcular
        try:
            # Evaluar expresión con π
            radians_numeric = float(radians.evalf())
            degrees = radians_numeric * 180 / math.pi
            
            steps.append({
                'title': '🔢 Sustitución',
                'content': f'{radians} × (180/π) = {radians_numeric:.6f} × (180/π)',
                'explanation': f'Primero evaluamos {radians} ≈ {radians_numeric:.6f} radianes'
            })
            
            steps.append({
                'title': '✅ Resultado en grados',
                'content': f'{degrees:.2f}°',
                'explanation': f'{radians} radianes = {degrees:.2f} grados'
            })
            
            return {
                'radians': radians_numeric,
                'degrees': degrees,
                'steps': steps
            }
        except:
            return {
                'radians': radians,
                'degrees': None,
                'steps': steps
            }
    
    @staticmethod
    def simplify_with_pi(expression):
        """
        Simplifica expresiones con π y muestra todas las formas
        
        Args:
            expression: Expresión de sympy
            
        Returns:
            dict con múltiples representaciones
        """
        steps = []
        
        # Forma original
        steps.append({
            'title': '📝 Expresión original',
            'content': str(expression),
            'explanation': 'Esta es la expresión que vamos a simplificar'
        })
        
        # Forma simplificada
        simplified = sp.simplify(expression)
        steps.append({
            'title': '🔄 Simplificación',
            'content': str(simplified),
            'explanation': 'Simplificamos la expresión algebraicamente'
        })
        
        # Si contiene π, mostrar valor con π
        if expression.has(sp.pi):
            # Intentar expresar como múltiplo de π
            factor = expression / sp.pi
            factor_simplified = sp.simplify(factor)
            
            if factor_simplified.is_rational:
                steps.append({
                    'title': '🥧 Forma con π',
                    'content': f'{factor_simplified}π',
                    'explanation': f'Expresamos como múltiplo de π: {expression} = {factor_simplified}π'
                })
        
        # Valor decimal
        decimal_value = float(expression.evalf(6))
        steps.append({
            'title': '🔢 Valor decimal',
            'content': f'{decimal_value:.6f}',
            'explanation': f'Aproximación decimal: {expression} ≈ {decimal_value:.6f}'
        })
        
        return {
            'original': expression,
            'simplified': simplified,
            'decimal': decimal_value,
            'steps': steps
        }
    
    @staticmethod
    def all_conversions(value):
        """
        Muestra todas las conversiones posibles de un valor
        
        Args:
            value: Valor a convertir (puede ser fracción, con π, etc.)
            
        Returns:
            dict con todas las formas
        """
        conversions = {
            'original': str(value),
            'forms': []
        }
        
        # Forma simplificada
        simplified = sp.simplify(value)
        conversions['forms'].append({
            'type': 'Simplificada',
            'value': str(simplified)
        })
        
        # Si es fracción
        if sp.denom(value) != 1:
            numerator = sp.numer(value)
            denominator = sp.denom(value)
            decimal = float(value.evalf(6))
            
            conversions['forms'].append({
                'type': 'Fracción',
                'value': f'{numerator}/{denominator}'
            })
            
            conversions['forms'].append({
                'type': 'Decimal',
                'value': f'{decimal:.6f}'
            })
        
        # Si contiene π (probablemente radianes)
        if value.has(sp.pi):
            radians = float(value.evalf())
            degrees = radians * 180 / math.pi
            
            conversions['forms'].append({
                'type': 'Radianes',
                'value': f'{radians:.6f} rad'
            })
            
            conversions['forms'].append({
                'type': 'Grados',
                'value': f'{degrees:.2f}°'
            })
        
        return conversions
