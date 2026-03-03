"""Solucionador de matrices con explicaciones didácticas"""
import sympy as sp
from sympy import Matrix
from steps.step_recorder import StepRecorder

class MatrixSolver:
    """Resuelve operaciones con matrices paso a paso"""
    
    def solve_system(self, A, b, variables=None):
        """
        Resuelve sistema Ax = b
        
        Args:
            A: Matriz de coeficientes
            b: Vector de términos independientes
            variables: Lista de nombres de variables
        """
        recorder = StepRecorder()
        
        n = A.rows
        
        # Paso 1: Sistema original
        if variables:
            system_str = self._format_system(A, b, variables)
            recorder.add_step(
                "📝 Sistema de ecuaciones",
                system_str,
                f"Sistema de {n} ecuaciones con {len(variables)} incógnitas"
            )
        
        # Paso 2: Forma matricial
        recorder.add_step(
            "🔢 Forma matricial Ax = b",
            f"A =\n{A}\n\nb =\n{b}",
            "Representamos el sistema como una multiplicación de matrices:\n"
            "• A es la matriz de coeficientes\n"
            "• x es el vector de incógnitas\n"
            "• b es el vector de términos independientes"
        )
        
        # Paso 3: Determinante
        det_A = A.det()
        recorder.add_step(
            "🎯 Calcular determinante de A",
            f"det(A) = {det_A}",
            "El determinante nos dice si el sistema tiene solución única:\n"
            "• Si det(A) ≠ 0: solución única\n"
            "• Si det(A) = 0: sin solución o infinitas soluciones"
        )
        
        solutions = None
        
        if det_A != 0:
            # Sistema con solución única
            recorder.add_step(
                "✅ Sistema compatible determinado",
                "det(A) ≠ 0",
                "El sistema tiene solución única porque el determinante es diferente de cero"
            )
            
            # Método 1: Matriz inversa
            recorder.add_step(
                "📚 Método 1: Matriz inversa",
                "x = A⁻¹ · b",
                "Si A es invertible, podemos calcular x = A⁻¹ · b"
            )
            
            # Calcular inversa
            A_inv = A.inv()
            recorder.add_step(
                "🔄 Calcular A⁻¹",
                f"A⁻¹ =\n{A_inv}",
                "La matriz inversa A⁻¹ cumple que A · A⁻¹ = I (identidad)"
            )
            
            # Solución
            x = A_inv * b
            recorder.add_step(
                "✨ Calcular x = A⁻¹ · b",
                f"x =\n{x}",
                "Multiplicamos la matriz inversa por el vector b"
            )
            
            # Método 2: Regla de Cramer (si es 2x2 o 3x3)
            if n <= 3:
                recorder.add_step(
                    "📚 Método 2: Regla de Cramer",
                    "Para cada variable xᵢ: xᵢ = det(Aᵢ) / det(A)",
                    "Donde Aᵢ es la matriz A con la columna i reemplazada por b"
                )
                
                for i in range(n):
                    A_i = A.copy()
                    A_i[:, i] = b
                    det_A_i = A_i.det()
                    
                    var_name = variables[i] if variables else f"x{i+1}"
                    recorder.add_step(
                        f"🔢 Calcular {var_name}",
                        f"{var_name} = det(A{i+1}) / det(A) = {det_A_i} / {det_A} = {x[i]}",
                        f"Reemplazamos la columna {i+1} de A con b y calculamos el determinante"
                    )
            
            # Formato de soluciones
            solutions = {}
            for i, var in enumerate(variables if variables else [f"x{i+1}" for i in range(n)]):
                solutions[str(var)] = x[i]
            
            # Verificación
            verification = A * x
            recorder.add_step(
                "✅ Verificación",
                f"A · x =\n{verification}\n\nb =\n{b}\n\nA · x = b ✓",
                "Comprobamos que la solución es correcta multiplicando A por x"
            )
            
        else:
            # Sistema sin solución única
            recorder.add_step(
                "⚠️ Sistema sin solución única",
                "det(A) = 0",
                "El sistema puede no tener solución o tener infinitas soluciones"
            )
            
            # Calcular rango
            rank_A = A.rank()
            rank_Ab = Matrix.hstack(A, b).rank()
            
            recorder.add_step(
                "🔍 Análisis de rangos",
                f"rango(A) = {rank_A}\n"
                f"rango(A|b) = {rank_Ab}",
                "Usamos el teorema de Rouché-Frobenius:\n"
                "• Si rango(A) = rango(A|b): sistema compatible\n"
                "• Si rango(A) < rango(A|b): sistema incompatible (sin solución)"
            )
            
            if rank_A == rank_Ab:
                if rank_A < n:
                    recorder.add_step(
                        "♾️ Sistema compatible indeterminado",
                        "Infinitas soluciones",
                        f"El sistema tiene {n - rank_A} grado(s) de libertad"
                    )
                    
                    # Intentar dar solución paramétrica
                    try:
                        # Resolver usando SymPy
                        if variables:
                            eqs = []
                            for i in range(n):
                                eq = sum(A[i, j] * variables[j] for j in range(len(variables))) - b[i]
                                eqs.append(eq)
                            
                            sol = sp.solve(eqs, variables)
                            recorder.add_step(
                                "📐 Solución paramétrica",
                                str(sol),
                                "Solución en función de parámetros libres"
                            )
                            solutions = sol
                    except:
                        pass
            else:
                recorder.add_step(
                    "❌ Sistema incompatible",
                    "Sin solución",
                    "El sistema no tiene solución porque rango(A) ≠ rango(A|b)"
                )
        
        return {
            'solutions': solutions,
            'steps': recorder.get_steps(),
            'determinant': det_A,
            'matrix_A': A,
            'vector_b': b
        }
    
    def _format_system(self, A, b, variables):
        """Formatea el sistema de ecuaciones"""
        lines = []
        for i in range(A.rows):
            terms = []
            for j in range(A.cols):
                coeff = A[i, j]
                var = str(variables[j]) if variables else f"x{j+1}"
                
                if coeff != 0:
                    if len(terms) == 0:
                        terms.append(f"{coeff}*{var}")
                    else:
                        sign = "+" if coeff > 0 else ""
                        terms.append(f"{sign}{coeff}*{var}")
            
            equation = " ".join(terms) + f" = {b[i]}"
            lines.append(equation)
        
        return "\n".join(lines)
    
    def matrix_operations(self, matrix):
        """Calcula propiedades de una matriz"""
        recorder = StepRecorder()
        
        recorder.add_step(
            "🔢 Matriz",
            str(matrix),
            f"Matriz de {matrix.rows}×{matrix.cols}"
        )
        
        # Determinante (solo para matrices cuadradas)
        if matrix.rows == matrix.cols:
            det = matrix.det()
            recorder.add_step(
                "🎯 Determinante",
                f"det = {det}",
                "El determinante indica si la matriz es invertible (det ≠ 0)"
            )
            
            # Matriz inversa
            if det != 0:
                inv = matrix.inv()
                recorder.add_step(
                    "🔄 Matriz inversa",
                    f"A⁻¹ =\n{inv}",
                    "La matriz inversa cumple: A · A⁻¹ = I"
                )
            else:
                recorder.add_step(
                    "⚠️ Matriz singular",
                    "No tiene inversa",
                    "La matriz no es invertible porque det = 0"
                )
            
            # Traza
            trace = matrix.trace()
            recorder.add_step(
                "➕ Traza",
                f"tr(A) = {trace}",
                "La traza es la suma de los elementos de la diagonal principal"
            )
            
            # Eigenvalores y eigenvectores
            try:
                eigenvals = matrix.eigenvals()
                recorder.add_step(
                    "🎲 Eigenvalores (valores propios)",
                    "\n".join([f"λ{i+1} = {val} (multiplicidad {mult})" 
                              for i, (val, mult) in enumerate(eigenvals.items())]),
                    "Los eigenvalores son las soluciones de det(A - λI) = 0"
                )
                
                eigenvects = matrix.eigenvects()
                for i, (eigenval, mult, vects) in enumerate(eigenvects, 1):
                    recorder.add_step(
                        f"↗️ Eigenvector {i}",
                        f"Para λ = {eigenval}:\n{vects[0]}",
                        f"Vector propio asociado a λ{i}"
                    )
            except:
                recorder.add_step(
                    "⚠️ Eigenvalores",
                    "No se pudieron calcular",
                    "Los eigenvalores pueden ser complejos o muy complicados"
                )
        
        # Rango
        rank = matrix.rank()
        recorder.add_step(
            "📏 Rango",
            f"rango(A) = {rank}",
            "El rango es el número de filas (o columnas) linealmente independientes"
        )
        
        # Transpuesta
        transpose = matrix.T
        recorder.add_step(
            "🔄 Matriz transpuesta",
            f"Aᵀ =\n{transpose}",
            "La transpuesta intercambia filas por columnas"
        )
        
        return {
            'determinant': det if matrix.rows == matrix.cols else None,
            'rank': rank,
            'steps': recorder.get_steps()
        }
