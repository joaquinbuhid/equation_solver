"""Solucionador de derivadas con gráficas"""
import sympy as sp
from steps.step_recorder import StepRecorder
import matplotlib.pyplot as plt
import numpy as np
from utils.plot_helper import get_plot_path, sanitize_filename, open_plot_in_browser

class DerivativeSolver:
    """Calcula derivadas con gráficas"""
    
    def solve(self, expression_str, variable='x', order=1, point=None):
        """Calcula derivada y genera gráfica"""
        recorder = StepRecorder()
        
        try:
            var = sp.Symbol(variable)
            expr = sp.sympify(expression_str.replace('^', '**'))
            
            # Paso 1: Función original
            recorder.add_step(
                "📝 Función original",
                f"f({variable}) = {expr}",
                f"Calcularemos la derivada de orden {order}"
            )
            
            # Calcular derivada
            current_derivative = expr
            for n in range(1, order + 1):
                current_derivative = sp.diff(current_derivative, var)
            
            # Simplificar
            current_derivative = sp.simplify(current_derivative)
            
            # Resultado
            recorder.add_step(
                f"🎯 Derivada de orden {order}",
                f"f{'′' * order}({variable}) = {current_derivative}",
                f"Resultado de derivar {order} {'vez' if order == 1 else 'veces'}"
            )
            
            # Evaluar en punto si se especifica
            if point is not None:
                try:
                    value = current_derivative.subs(var, point)
                    value_numeric = float(value.evalf(6))
                    
                    recorder.add_step(
                        f"📍 Evaluación en {variable} = {point}",
                        f"f{'′' * order}({point}) = {value_numeric:.6f}",
                        f"Valor de la derivada en x = {point}"
                    )
                    
                    if order == 1:
                        if value_numeric > 0:
                            interp = "función creciente (pendiente positiva)"
                        elif value_numeric < 0:
                            interp = "función decreciente (pendiente negativa)"
                        else:
                            interp = "punto crítico (pendiente = 0)"
                        
                        recorder.add_step(
                            "💡 Interpretación",
                            interp,
                            f"En x = {point}, la {interp}"
                        )
                except:
                    pass
            
            # Generar gráfica
            graph_file = None
            try:
                graph_file = self._plot_derivative(expr, current_derivative, var, order, point)
                if graph_file:
                    recorder.add_step(
                        "📊 Gráfica generada",
                        "Visualización guardada",
                        "La gráfica muestra la función y su derivada"
                    )
            except:
                pass
            
            return {
                'original': expr,
                'derivative': current_derivative,
                'order': order,
                'steps': recorder.get_steps(),
                'graph': graph_file
            }
            
        except Exception as e:
            raise ValueError(f"Error: {e}")
    
    def _plot_derivative(self, original, derivative, var, order, point):
        """Genera gráfica de función y derivada"""
        try:
            # Convertir a funciones numpy
            f_orig = sp.lambdify(var, original, modules=['numpy', 'sympy'])
            f_deriv = sp.lambdify(var, derivative, modules=['numpy', 'sympy'])
            
            # Rango
            if point is not None:
                x_min, x_max = point - 5, point + 5
            else:
                x_min, x_max = -10, 10
            
            x = np.linspace(x_min, x_max, 500)
            
            # Evaluar
            try:
                y_orig = np.array([float(f_orig(xi)) for xi in x])
                y_deriv = np.array([float(f_deriv(xi)) for xi in x])
            except:
                return None
            
            # Crear figura con dos subplots
            fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
            
            # Gráfica 1: Función original
            ax1.plot(x, y_orig, 'b-', linewidth=2, label='f(x)')
            ax1.axhline(y=0, color='k', linewidth=0.5)
            ax1.axvline(x=0, color='k', linewidth=0.5)
            ax1.grid(True, alpha=0.3)
            ax1.set_ylabel('f(x)', fontsize=12, fontweight='bold')
            ax1.set_title('Función original', fontsize=13, fontweight='bold')
            ax1.legend(loc='best')
            
            # Marcar punto si existe
            if point is not None:
                try:
                    y_point = float(original.subs(var, point))
                    ax1.plot(point, y_point, 'ro', markersize=10, 
                            label=f'({point}, {y_point:.2f})')
                    ax1.legend(loc='best')
                except:
                    pass
            
            # Gráfica 2: Derivada
            ax2.plot(x, y_deriv, 'r-', linewidth=2, label=f"f{'′' * order}(x)")
            ax2.axhline(y=0, color='k', linewidth=0.5)
            ax2.axvline(x=0, color='k', linewidth=0.5)
            ax2.grid(True, alpha=0.3)
            ax2.set_xlabel('x', fontsize=12, fontweight='bold')
            ax2.set_ylabel(f"f{'′' * order}(x)", fontsize=12, fontweight='bold')
            ax2.set_title(f'Derivada de orden {order}', fontsize=13, fontweight='bold')
            ax2.legend(loc='best')
            
            # Marcar punto en derivada
            if point is not None:
                try:
                    y_deriv_point = float(derivative.subs(var, point))
                    ax2.plot(point, y_deriv_point, 'ro', markersize=10,
                            label=f"f'({point}) = {y_deriv_point:.2f}")
                    ax2.legend(loc='best')
                except:
                    pass
            
            plt.tight_layout()

            # Guardar con nombre descriptivo
            func_name = sanitize_filename(str(original))
            filename = get_plot_path(f'derivada_{func_name}.png')
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            plt.close()

            # Abrir en navegador
            open_plot_in_browser(filename)

            return filename
            
        except Exception as e:
            return None
