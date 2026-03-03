"""Parser universal - acepta cualquier notación"""
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

class InputParser:
    def __init__(self):
        self.transformations = (standard_transformations + 
                               (implicit_multiplication_application,))
    
    def parse(self, equation_str: str) -> tuple:
        """Parsea ecuaciones con soporte universal"""
        try:
            original = equation_str
            equation_str = equation_str.replace(" ", "")
            
            # Unicode y símbolos especiales
            replacements = {
                '×': '*', '÷': '/', '²': '^2', '³': '^3', '⁴': '^4',
                '√': 'sqrt', 'π': 'pi', '−': '-', '·': '*',
                '^': '**',  # IMPORTANTE: convertir ^ a **
            }
            
            for old, new in replacements.items():
                equation_str = equation_str.replace(old, new)
            
            # Funciones en español
            spanish = {
                'ln(': 'log(', 'sen(': 'sin(', 'tg(': 'tan(',
                'arctg(': 'atan(', 'arcsen(': 'asin(', 'arccos(': 'acos(',
                'raiz(': 'sqrt(',
            }
            
            for esp, eng in spanish.items():
                equation_str = equation_str.replace(esp, eng)
            
            # Separar por =
            if "=" in equation_str:
                left, right = equation_str.split("=", 1)
            else:
                left, right = equation_str, "0"
            
            # Parsear
            left_expr = parse_expr(left, transformations=self.transformations)
            right_expr = parse_expr(right, transformations=self.transformations)
            variables = left_expr.free_symbols.union(right_expr.free_symbols)
            
            return left_expr, right_expr, variables
            
        except Exception as e:
            raise ValueError(
                f"No pude entender: '{original}'\n"
                f"Error: {e}\n\n"
                f"💡 Recuerda:\n"
                f"  • Usa 'x' minúscula\n"
                f"  • Pon * entre número y variable: 3*x\n"
                f"  • Potencias: x^2 o x**2\n"
                f"  • Escribe 'ayuda' para ejemplos"
            )
