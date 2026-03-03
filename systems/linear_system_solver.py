"""Solucionador completo de sistemas de ecuaciones lineales"""
import numpy as np
import sympy as sp
from sympy import symbols, Eq, solve, Matrix
import matplotlib.pyplot as plt

class LinearSystemSolver:
    """Resuelve sistemas lineales de cualquier tamaño"""
    
    def __init__(self):
        self.methods = ['elimination', 'matrix', 'cramer']
    
    def solve_2x2_system(self, eq1, eq2, vars_list=['x', 'y']):
        """Resuelve sistema 2x2 con múltiples métodos"""
        steps = []
        
        x, y = symbols(vars_list)
        
        steps.append({
            'title': 'Sistema de ecuaciones 2×2',
            'content': f"Ecuación 1: {eq1}\nEcuación 2: {eq2}",
            'explanation': f"Variables: {vars_list[0]}, {vars_list[1]}"
        })
        
        try:
            # Parsear ecuaciones
            if '=' in eq1:
                left1, right1 = eq1.split('=')
                eq1_expr = sp.sympify(f"({left1}) - ({right1})")
            else:
                eq1_expr = sp.sympify(eq1)
            
            if '=' in eq2:
                left2, right2 = eq2.split('=')
                eq2_expr = sp.sympify(f"({left2}) - ({right2})")
            else:
                eq2_expr = sp.sympify(eq2)
            
            # Crear ecuaciones
            equation1 = Eq(eq1_expr, 0)
            equation2 = Eq(eq2_expr, 0)
            
            steps.append({
                'title': 'Ecuaciones en forma estándar',
                'content': f"f₁(x,y) = {eq1_expr} = 0\nf₂(x,y) = {eq2_expr} = 0",
                'explanation': "Forma estándar para resolución"
            })
            
            # Método 1: Eliminación
            solution_elim = self._solve_by_elimination(eq1_expr, eq2_expr, vars_list, steps)
            
            # Método 2: Matricial
            solution_matrix = self._solve_by_matrix_2x2(eq1_expr, eq2_expr, vars_list, steps)
            
            # Método 3: SymPy (verificación)
            solution_sympy = solve([equation1, equation2], [x, y])
            
            steps.append({
                'title': 'Verificación con SymPy',
                'content': f"Solución: {solution_sympy}",
                'explanation': "Verificación usando métodos simbólicos"
            })
            
            return {
                'steps': steps,
                'solution': solution_sympy,
                'solutions_by_method': {
                    'elimination': solution_elim,
                    'matrix': solution_matrix,
                    'sympy': solution_sympy
                },
                'system_type': '2x2_linear'
            }
            
        except Exception as e:
            return {
                'steps': steps,
                'error': f"Error resolviendo sistema: {str(e)}",
                'solution': None
            }
    
    def solve_3x3_system(self, eq1, eq2, eq3, vars_list=['x', 'y', 'z']):
        """Resuelve sistema 3x3"""
        steps = []
        
        x, y, z = symbols(vars_list)
        
        steps.append({
            'title': 'Sistema de ecuaciones 3×3',
            'content': f"Ecuación 1: {eq1}\nEcuación 2: {eq2}\nEcuación 3: {eq3}",
            'explanation': f"Variables: {', '.join(vars_list)}"
        })
        
        try:
            # Parsear ecuaciones
            equations = []
            eq_exprs = []
            
            for i, eq in enumerate([eq1, eq2, eq3], 1):
                if '=' in eq:
                    left, right = eq.split('=')
                    expr = sp.sympify(f"({left}) - ({right})")
                else:
                    expr = sp.sympify(eq)
                
                eq_exprs.append(expr)
                equations.append(Eq(expr, 0))
            
            steps.append({
                'title': 'Sistema en forma matricial',
                'content': "Ax = b",
                'explanation': "Extraer coeficientes para forma matricial"
            })
            
            # Extraer coeficientes
            A_matrix, b_vector = self._extract_coefficients_3x3(eq_exprs, vars_list)
            
            steps.append({
                'title': 'Matriz de coeficientes',
                'content': f"A = \n{A_matrix}\nb = {b_vector}",
                'explanation': "Coeficientes del sistema lineal"
            })
            
            # Calcular determinante
            det = float(A_matrix.det())
            
            steps.append({
                'title': 'Determinante',
                'content': f"det(A) = {det:.6f}",
                'explanation': "Si det ≠ 0, hay solución única"
            })
            
            if abs(det) > 1e-10:
                # Resolver
                solution = solve(equations, [x, y, z])
                
                steps.append({
                    'title': 'Solución del sistema',
                    'content': f"{vars_list[0]} = {solution[x]}\n{vars_list[1]} = {solution[y]}\n{vars_list[2]} = {solution[z]}",
                    'explanation': "Solución única encontrada"
                })
                
                return {
                    'steps': steps,
                    'solution': solution,
                    'determinant': det,
                    'matrix_A': A_matrix,
                    'vector_b': b_vector,
                    'system_type': '3x3_linear'
                }
            else:
                steps.append({
                    'title': 'Sistema singular',
                    'content': "det(A) ≈ 0",
                    'explanation': "Sin solución única (infinitas soluciones o inconsistente)"
                })
                
                return {
                    'steps': steps,
                    'solution': None,
                    'determinant': det,
                    'system_type': '3x3_singular'
                }
                
        except Exception as e:
            return {
                'steps': steps,
                'error': f"Error: {str(e)}",
                'solution': None
            }
    
    def _solve_by_elimination(self, eq1, eq2, vars_list, steps):
        """Resolver por eliminación"""
        try:
            x, y = symbols(vars_list)
            
            # Resolver primera ecuación para x en términos de y
            x_from_eq1 = solve(eq1, x)
            
            if x_from_eq1:
                steps.append({
                    'title': 'Método de eliminación - Paso 1',
                    'content': f"De ecuación 1: {vars_list[0]} = {x_from_eq1[0]}",
                    'explanation': f"Despejar {vars_list[0]} de la primera ecuación"
                })
                
                # Sustituir en segunda ecuación
                eq2_substituted = eq2.subs(x, x_from_eq1[0])
                
                steps.append({
                    'title': 'Método de eliminación - Paso 2',
                    'content': f"Sustituyendo en ecuación 2: {eq2_substituted} = 0",
                    'explanation': f"Sustituir {vars_list[0]} en ecuación 2"
                })
                
                # Resolver para y
                y_solution = solve(eq2_substituted, y)
                
                if y_solution:
                    y_val = y_solution[0]
                    x_val = x_from_eq1[0].subs(y, y_val)
                    
                    steps.append({
                        'title': 'Método de eliminación - Solución',
                        'content': f"{vars_list[0]} = {x_val}, {vars_list[1]} = {y_val}",
                        'explanation': "Solución por eliminación"
                    })
                    
                    return {x: x_val, y: y_val}
            
            return None
            
        except:
            return None
    
    def _solve_by_matrix_2x2(self, eq1, eq2, vars_list, steps):
        """Resolver por método matricial"""
        try:
            x, y = symbols(vars_list)
            
            # Extraer coeficientes
            a11 = float(eq1.coeff(x, 1) or 0)
            a12 = float(eq1.coeff(y, 1) or 0)
            b1 = -float(eq1.subs([(x, 0), (y, 0)]) or 0)
            
            a21 = float(eq2.coeff(x, 1) or 0)
            a22 = float(eq2.coeff(y, 1) or 0)
            b2 = -float(eq2.subs([(x, 0), (y, 0)]) or 0)
            
            A = Matrix([[a11, a12], [a21, a22]])
            b = Matrix([b1, b2])
            
            steps.append({
                'title': 'Método matricial',
                'content': f"A = {A}, b = {b}",
                'explanation': "Matriz de coeficientes y vector de términos independientes"
            })
            
            # Resolver Ax = b
            if A.det() != 0:
                solution = A.inv() * b
                
                steps.append({
                    'title': 'Solución matricial',
                    'content': f"{vars_list[0]} = {solution[0]}, {vars_list[1]} = {solution[1]}",
                    'explanation': "x = A⁻¹b"
                })
                
                return {x: solution[0], y: solution[1]}
            
            return None
            
        except:
            return None
    
    def _extract_coefficients_3x3(self, equations, vars_list):
        """Extrae coeficientes para sistema 3x3"""
        x, y, z = symbols(vars_list)
        
        A_data = []
        b_data = []
        
        for eq in equations:
            # Coeficientes de x, y, z
            a = float(eq.coeff(x, 1) or 0)
            b_coeff = float(eq.coeff(y, 1) or 0)
            c = float(eq.coeff(z, 1) or 0)
            
            # Término independiente
            d = -float(eq.subs([(x, 0), (y, 0), (z, 0)]) or 0)
            
            A_data.append([a, b_coeff, c])
            b_data.append(d)
        
        return Matrix(A_data), Matrix(b_data)
