"""Parser para matrices y sistemas de ecuaciones"""
import sympy as sp
from sympy import Matrix
import re

class MatrixParser:
    """Parsea matrices y sistemas de ecuaciones"""
    
    def parse_matrix(self, matrix_str: str):
        """
        Parsea una matriz desde string
        
        Formatos aceptados:
        - [[1,2],[3,4]]
        - [1,2;3,4]
        - 1 2; 3 4
        """
        try:
            # Limpiar entrada
            matrix_str = matrix_str.strip()
            
            # Formato [[1,2],[3,4]]
            if matrix_str.startswith('[['):
                rows = eval(matrix_str)
                return Matrix(rows)
            
            # Formato [1,2;3,4] o 1 2; 3 4
            matrix_str = matrix_str.replace('[', '').replace(']', '')
            
            # Separar por punto y coma o salto de línea
            rows = []
            for row_str in matrix_str.split(';'):
                row_str = row_str.strip()
                if row_str:
                    # Separar por comas o espacios
                    row = [sp.sympify(x.strip()) for x in re.split(r'[,\s]+', row_str)]
                    rows.append(row)
            
            return Matrix(rows)
            
        except Exception as e:
            raise ValueError(f"Error al parsear matriz: {e}\n"
                           f"Formatos válidos:\n"
                           f"  • [[1,2],[3,4]]\n"
                           f"  • [1,2;3,4]\n"
                           f"  • 1 2; 3 4")
    
    def parse_system(self, equations: list):
        """
        Parsea un sistema de ecuaciones y lo convierte en forma matricial Ax = b
        
        Ejemplo: ['2*x + 3*y = 5', 'x - y = 1']
        Retorna: A (coeficientes), b (términos independientes), variables
        """
        try:
            from parser.input_parser import InputParser
            parser = InputParser()
            
            all_equations = []
            all_vars = set()
            
            for eq_str in equations:
                left, right, variables = parser.parse(eq_str)
                all_equations.append((left, right))
                all_vars.update(variables)
            
            # Ordenar variables alfabéticamente
            vars_list = sorted(all_vars, key=lambda x: str(x))
            
            # Construir matriz de coeficientes y vector de términos
            A_rows = []
            b_rows = []
            
            for left, right in all_equations:
                row = []
                for var in vars_list:
                    # Obtener coeficiente de la variable
                    coeff = sp.collect(left, var).coeff(var)
                    if coeff is None:
                        coeff = 0
                    row.append(coeff)
                A_rows.append(row)
                
                # Término independiente
                expr = left - right
                independent = -expr.as_independent(*vars_list)[0]
                b_rows.append([independent])
            
            A = Matrix(A_rows)
            b = Matrix(b_rows)
            
            return A, b, vars_list
            
        except Exception as e:
            raise ValueError(f"Error al parsear sistema: {e}")
