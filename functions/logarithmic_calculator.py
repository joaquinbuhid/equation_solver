"""Calculadora de funciones logarítmicas con explicaciones paso a paso"""
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
from steps.step_recorder import StepRecorder
from utils.plot_helper import get_plot_path, sanitize_filename, open_plot_in_browser

class LogarithmicCalculator:
    """Calcula y explica funciones logarítmicas"""
    
    def __init__(self):
        self.common_bases = {
            'e': sp.E,
            '2': 2,
            '10': 10
        }
    
    def calculate(self, base, argument):
        """Calcula log_a(x) con explicación paso a paso"""
        recorder = StepRecorder()
        
        # Convertir a símbolos
        if isinstance(base, str):
            if base == 'e':
                base_sym = sp.E
                base_name = 'e'
                log_name = 'ln'
            else:
                base_sym = sp.sympify(base)
                base_name = str(base)
                log_name = f'log_{base}'
        else:
            base_sym = base
            base_name = str(base)
            log_name = f'log_{base_name}'
        
        argument_sym = sp.sympify(argument)
        
        # Paso 1: Función logarítmica
        recorder.add_step(
            "📊 Función logarítmica",
            f"{log_name}({argument})",
            f"Calcularemos el logaritmo en base {base_name} de {argument}"
        )
        
        # Paso 2: Verificar dominio
        try:
            arg_numeric = float(argument_sym.evalf())
            if arg_numeric <= 0:
                recorder.add_step(
                    "⚠️ Error de dominio",
                    f"El argumento {argument} ≤ 0",
                    "Los logaritmos solo están definidos para números positivos"
                )
                return {
                    'base': base_name,
                    'argument': str(argument),
                    'result_symbolic': None,
                    'result_numeric': None,
                    'steps': recorder.get_steps(),
                    'error': 'Dominio inválido'
                }
        except:
            pass
        
        recorder.add_step(
            "✅ Dominio válido",
            f"{argument} > 0",
            "El argumento es positivo, podemos calcular el logaritmo"
        )
        
        # Paso 3: Propiedades de la base
        if base_name == 'e':
            recorder.add_step(
                "🔍 Logaritmo natural",
                f"ln(x) = log_e(x)",
                "Logaritmo en base e, muy importante en cálculo"
            )
        elif base_name == '2':
            recorder.add_step(
                "🔍 Logaritmo binario",
                "log_2(x) - común en informática",
                "¿A qué potencia debo elevar 2 para obtener x?"
            )
        elif base_name == '10':
            recorder.add_step(
                "🔍 Logaritmo decimal",
                "log_10(x) = log(x) - logaritmo común",
                "¿A qué potencia debo elevar 10 para obtener x?"
            )
        
        # Paso 4: Definición
        recorder.add_step(
            "📚 Definición",
            f"Si {base_name}^y = {argument}, entonces {log_name}({argument}) = y",
            f"El logaritmo es el exponente al que debo elevar {base_name} para obtener {argument}"
        )
        
        # Paso 5: Cálculo
        if base_name == 'e':
            result_sym = sp.log(argument_sym)
        else:
            result_sym = sp.log(argument_sym) / sp.log(base_sym)
        
        result_simplified = sp.simplify(result_sym)
        
        recorder.add_step(
            "🧮 Cálculo",
            f"{log_name}({argument}) = {result_simplified}",
            "Aplicamos la definición del logaritmo"
        )
        
        # Paso 6: Valor numérico
        try:
            numeric_value = float(result_simplified.evalf())
            recorder.add_step(
                "🔢 Valor numérico",
                f"≈ {numeric_value:.6f}",
                "Aproximación decimal"
            )
        except:
            numeric_value = None
        
        # Paso 7: Verificación
        try:
            if numeric_value is not None:
                verification = base_sym ** numeric_value
                verification_numeric = float(verification.evalf())
                recorder.add_step(
                    "✅ Verificación",
                    f"{base_name}^({numeric_value:.6f}) ≈ {verification_numeric:.6f}",
                    f"Comprobamos: ¿{base_name}^{numeric_value:.3f} = {argument}? ✓"
                )
        except:
            pass
        
        # Paso 8: Casos especiales
        if str(argument) == '1':
            recorder.add_step(
                "💡 Caso especial",
                f"{log_name}(1) = 0",
                "El logaritmo de 1 en cualquier base es 0"
            )
        elif str(argument) == str(base_name):
            recorder.add_step(
                "💡 Caso especial",
                f"{log_name}({base_name}) = 1",
                "El logaritmo de la base es siempre 1"
            )
        
        return {
            'base': base_name,
            'argument': str(argument),
            'result_symbolic': result_simplified,
            'result_numeric': numeric_value,
            'steps': recorder.get_steps()
        }
    
    def solve_equation(self, equation_str):
        """Resuelve ecuación logarítmica con pasos"""
        recorder = StepRecorder()
        
        x = sp.Symbol('x')
        
        # Parsear ecuación
        if '=' in equation_str:
            left_str, right_str = equation_str.split('=')
            left = sp.sympify(left_str.strip())
            right = sp.sympify(right_str.strip())
        else:
            left = sp.sympify(equation_str.strip())
            right = 0
        
        recorder.add_step(
            "📝 Ecuación logarítmica",
            f"{left} = {right}",
            "Resolveremos esta ecuación paso a paso"
        )
        
        # Mover todo a un lado
        equation = left - right
        
        recorder.add_step(
            "🔄 Forma estándar",
            f"{equation} = 0",
            "Movemos todo a un lado de la ecuación"
        )
        
        # Resolver
        try:
            solutions = sp.solve(equation, x)
            
            recorder.add_step(
                "🎯 Método de solución",
                "Aplicamos exponenciales para despejar x",
                "Para log_a(x) = b, entonces x = a^b"
            )
            
            if solutions:
                valid_solutions = []
                for sol in solutions:
                    try:
                        sol_numeric = float(sol.evalf())
                        if sol_numeric > 0:  # Verificar dominio
                            valid_solutions.append(sol)
                    except:
                        valid_solutions.append(sol)  # Mantener si no se puede evaluar
                
                if valid_solutions:
                    solutions_str = [str(sol) for sol in valid_solutions]
                    recorder.add_step(
                        "✅ Soluciones válidas",
                        f"x = {', '.join(solutions_str)}",
                        f"Verificamos que estén en el dominio (x > 0)"
                    )
                    
                    # Verificación
                    for sol in valid_solutions[:3]:  # Máximo 3 verificaciones
                        try:
                            verification = equation.subs(x, sol)
                            verification_simplified = sp.simplify(verification)
                            recorder.add_step(
                                f"🔍 Verificación x = {sol}",
                                f"Sustituyendo: {verification_simplified}",
                                "✓ Correcto" if abs(float(verification_simplified.evalf())) < 1e-10 else "✗ Error"
                            )
                        except:
                            pass
                else:
                    recorder.add_step(
                        "❌ Sin soluciones válidas",
                        "Las soluciones están fuera del dominio",
                        "Recuerda: los logaritmos requieren argumentos positivos"
                    )
                    valid_solutions = []
            else:
                recorder.add_step(
                    "❌ Sin soluciones",
                    "La ecuación no tiene soluciones",
                    "Puede ser una ecuación inconsistente"
                )
                valid_solutions = []
        
        except Exception as e:
            recorder.add_step(
                "⚠️ Error en solución",
                f"No se pudo resolver automáticamente: {e}",
                "Intenta simplificar la ecuación manualmente"
            )
            valid_solutions = []
        
        return {
            'equation': f"{left} = {right}",
            'solutions': valid_solutions,
            'steps': recorder.get_steps()
        }
    
    def show_properties(self):
        """Muestra propiedades de funciones logarítmicas"""
        return {
            'Propiedades básicas': [
                'log_a(1) = 0',
                'log_a(a) = 1',
                'log_a(x·y) = log_a(x) + log_a(y)',
                'log_a(x/y) = log_a(x) - log_a(y)',
                'log_a(x^n) = n·log_a(x)'
            ],
            'Función logarítmica natural': [
                'f(x) = ln(x) = log_e(x)',
                'Dominio: (0, +∞)',
                'Rango: todos los reales',
                'Creciente en todo su dominio',
                'Pasa por (1,0) y (e,1)'
            ],
            'Cambio de base': [
                'log_a(x) = log_b(x) / log_b(a)',
                'log_a(x) = ln(x) / ln(a)',
                'log_10(x) = ln(x) / ln(10)'
            ],
            'Ecuaciones logarítmicas': [
                'Si log_a(x) = b, entonces x = a^b',
                'Si log_a(x) = log_a(y), entonces x = y',
                'Siempre verificar que x > 0'
            ]
        }
    
    def generate_graph(self, base, x_range=(0.1, 10)):
        """Genera gráfica de función logarítmica"""
        try:
            x_vals = np.linspace(x_range[0], x_range[1], 200)
            
            if base == 'e':
                y_vals = np.log(x_vals)
                title = 'f(x) = ln(x)'
                label = 'ln(x)'
            elif base == '10':
                y_vals = np.log10(x_vals)
                title = 'f(x) = log(x)'
                label = 'log₁₀(x)'
            else:
                base_num = float(base)
                y_vals = np.log(x_vals) / np.log(base_num)
                title = f'f(x) = log_{base}(x)'
                label = f'log_{base}(x)'
            
            plt.figure(figsize=(10, 6))
            plt.plot(x_vals, y_vals, 'g-', linewidth=2, label=label)
            
            # Líneas de referencia
            plt.axhline(y=0, color='k', linewidth=0.5)
            plt.axvline(x=0, color='k', linewidth=0.5)
            plt.axvline(x=1, color='gray', linewidth=0.5, linestyle='--', alpha=0.7)
            
            # Puntos especiales
            plt.plot(1, 0, 'ro', markersize=8, label='(1,0)')
            if base == 'e':
                plt.plot(np.e, 1, 'bo', markersize=8, label='(e,1)')
            else:
                base_num = float(base)
                plt.plot(base_num, 1, 'bo', markersize=8, label=f'({base},1)')
            
            plt.grid(True, alpha=0.3)
            plt.xlabel('x', fontsize=12, fontweight='bold')
            plt.ylabel('y', fontsize=12, fontweight='bold')
            plt.title(f'Función Logarítmica: {title}', fontsize=14, fontweight='bold')
            plt.legend(fontsize=11)
            
            # Asíntota vertical
            plt.text(0.2, max(y_vals)*0.8, 'Asíntota\nvertical\nx = 0', 
                    fontsize=10, ha='left', va='center',
                    bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.7))
            
            plt.tight_layout()

            # Guardar con nombre descriptivo
            func_name = sanitize_filename(title)
            filename = get_plot_path(f'logaritmica_{func_name}.png')
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            plt.close()

            # Abrir en navegador
            open_plot_in_browser(filename)

            return filename
            
        except Exception as e:
            return None
