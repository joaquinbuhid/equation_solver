"""Solucionador de integrales con gráficas"""
import sympy as sp
from steps.step_recorder import StepRecorder
import matplotlib.pyplot as plt
import numpy as np
from utils.plot_helper import get_plot_path, sanitize_filename, open_plot_in_browser

class IntegralSolver:
    """Calcula integrales con gráficas"""
    
    def solve_indefinite(self, expression_str, variable='x'):
        """Calcula integral indefinida con gráfica"""
        recorder = StepRecorder()
        
        try:
            var = sp.Symbol(variable)
            expr = sp.sympify(expression_str.replace('^', '**'))
            
            # Paso 1
            recorder.add_step(
                "📝 Integral indefinida",
                f"∫ {expr} d{variable}",
                "Calcularemos la primitiva (antiderivada)"
            )
            
            # Integrar
            integral = sp.integrate(expr, var)
            
            # Resultado
            recorder.add_step(
                "🎯 Resultado",
                f"∫ {expr} d{variable} = {integral} + C",
                "No olvidar la constante de integración C"
            )
            
            # Verificación
            derivative = sp.diff(integral, var)
            recorder.add_step(
                "✅ Verificación",
                f"d/d{variable}[{integral}] = {sp.simplify(derivative)}",
                "Verificamos derivando el resultado"
            )
            
            # Generar gráfica mostrando f(x) y F(x)
            graph_file = None
            try:
                graph_file = self._plot_indefinite(expr, integral, var)
                if graph_file:
                    recorder.add_step(
                        "📊 Gráfica generada",
                        "Visualización de f(x) y F(x)",
                        "La gráfica muestra la función original y su primitiva"
                    )
            except:
                pass
            
            return {
                'integral': integral,
                'original': expr,
                'steps': recorder.get_steps(),
                'type': 'indefinida',
                'graph': graph_file
            }
            
        except Exception as e:
            raise ValueError(f"Error: {e}")
    
    def _plot_indefinite(self, original, primitive, var):
        """Genera gráfica de f(x) y F(x) para integral indefinida"""
        try:
            # Convertir a funciones numpy
            f = sp.lambdify(var, original, modules=['numpy', 'sympy'])
            F = sp.lambdify(var, primitive, modules=['numpy', 'sympy'])
            
            # Rango
            x = np.linspace(-5, 5, 500)
            
            # Evaluar
            try:
                y_f = np.array([float(f(xi)) for xi in x])
                y_F = np.array([float(F(xi)) for xi in x])
            except:
                return None
            
            # Crear figura con dos subplots
            fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
            
            # Gráfica 1: Función original f(x)
            ax1.plot(x, y_f, 'b-', linewidth=2, label=f'f(x) = {original}')
            ax1.axhline(y=0, color='k', linewidth=0.5)
            ax1.axvline(x=0, color='k', linewidth=0.5)
            ax1.grid(True, alpha=0.3)
            ax1.set_ylabel('f(x)', fontsize=12, fontweight='bold')
            ax1.set_title('Función original (integrando)', fontsize=13, fontweight='bold')
            ax1.legend(loc='best', fontsize=10)
            
            # Gráfica 2: Primitiva F(x)
            ax2.plot(x, y_F, 'g-', linewidth=2, label=f'F(x) = {primitive} + C')
            ax2.axhline(y=0, color='k', linewidth=0.5)
            ax2.axvline(x=0, color='k', linewidth=0.5)
            ax2.grid(True, alpha=0.3)
            ax2.set_xlabel('x', fontsize=12, fontweight='bold')
            ax2.set_ylabel('F(x)', fontsize=12, fontweight='bold')
            ax2.set_title('Primitiva (antiderivada)', fontsize=13, fontweight='bold')
            ax2.legend(loc='best', fontsize=10)
            
            # Texto explicativo
            fig.text(0.5, 0.02, 'Nota: F\'(x) = f(x)  (la derivada de F es f)', 
                    ha='center', fontsize=11, style='italic', color='blue')
            
            plt.tight_layout()
            plt.subplots_adjust(bottom=0.08)

            # Guardar con nombre descriptivo
            func_name = sanitize_filename(str(original))
            filename = get_plot_path(f'integral_indefinida_{func_name}.png')
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            plt.close()

            # Abrir en navegador
            open_plot_in_browser(filename)

            return filename
            
        except Exception as e:
            return None
    
    def solve_definite(self, expression_str, variable='x', lower=0, upper=1):
        """Calcula integral definida con gráfica"""
        recorder = StepRecorder()
        
        try:
            var = sp.Symbol(variable)
            expr = sp.sympify(expression_str.replace('^', '**'))
            a = sp.sympify(lower)
            b = sp.sympify(upper)
            
            # Paso 1
            recorder.add_step(
                "📝 Integral definida",
                f"∫[{a} → {b}] {expr} d{variable}",
                f"Integral desde {variable}={a} hasta {variable}={b}"
            )
            
            # Calcular primitiva
            primitive = sp.integrate(expr, var)
            
            recorder.add_step(
                "🔍 Primitiva",
                f"F({variable}) = {primitive}",
                "Primero encontramos una primitiva"
            )
            
            # Evaluar en límites
            F_upper = primitive.subs(var, b)
            F_lower = primitive.subs(var, a)
            
            recorder.add_step(
                "📐 Teorema fundamental",
                f"F({b}) - F({a}) = {F_upper} - {F_lower}",
                "Evaluamos en los límites y restamos"
            )
            
            # Resultado
            result = F_upper - F_lower
            result_simplified = sp.simplify(result)
            
            recorder.add_step(
                "🎯 Resultado",
                f"{result_simplified}",
                "Valor de la integral definida"
            )
            
            # Valor numérico
            numeric_value = None
            try:
                numeric_value = float(result_simplified.evalf())
                recorder.add_step(
                    "🔢 Valor numérico",
                    f"≈ {numeric_value:.6f}",
                    "Aproximación decimal"
                )
                
                # Interpretación
                if numeric_value > 0:
                    interp = f"Área de {numeric_value:.4f} unidades² por encima del eje X"
                elif numeric_value < 0:
                    interp = f"Área de {abs(numeric_value):.4f} unidades² por debajo del eje X"
                else:
                    interp = "Área neta = 0 (áreas positivas y negativas se cancelan)"
                
                recorder.add_step(
                    "💡 Interpretación geométrica",
                    interp,
                    "La integral representa el área entre la curva y el eje X"
                )
            except:
                pass
            
            # Generar gráfica
            graph_file = None
            try:
                graph_file = self._plot_definite(expr, var, float(a), float(b), numeric_value)
                if graph_file:
                    recorder.add_step(
                        "📊 Gráfica generada",
                        "Visualización del área bajo la curva",
                        "La región sombreada representa la integral"
                    )
            except:
                pass
            
            return {
                'result': result_simplified,
                'numeric': numeric_value,
                'original': expr,
                'limits': (a, b),
                'steps': recorder.get_steps(),
                'type': 'definida',
                'graph': graph_file
            }
            
        except Exception as e:
            raise ValueError(f"Error: {e}")
    
    def _plot_definite(self, expr, var, a, b, area_value):
        """Genera gráfica del área bajo la curva"""
        try:
            # Convertir a función numpy
            f = sp.lambdify(var, expr, modules=['numpy', 'sympy'])
            
            # Rango extendido
            margin = max(abs(b - a) * 0.3, 1)
            x_min = a - margin
            x_max = b + margin
            
            # Puntos para la curva completa
            x = np.linspace(x_min, x_max, 500)
            
            try:
                y = np.array([float(f(xi)) for xi in x])
            except:
                return None
            
            # Crear figura
            fig, ax = plt.subplots(figsize=(10, 6))
            
            # Curva completa
            ax.plot(x, y, 'b-', linewidth=2, label=f'f(x) = {expr}')
            
            # Área sombreada (región de integración)
            x_fill = np.linspace(a, b, 200)
            y_fill = np.array([float(f(xi)) for xi in x_fill])
            
            # Sombrear positivo en verde, negativo en rojo
            y_pos = np.where(y_fill >= 0, y_fill, 0)
            y_neg = np.where(y_fill < 0, y_fill, 0)
            
            ax.fill_between(x_fill, 0, y_pos, alpha=0.4, color='green',
                           label=f'Área positiva')
            ax.fill_between(x_fill, 0, y_neg, alpha=0.4, color='red',
                           label=f'Área negativa')
            
            # Líneas verticales en los límites
            ax.axvline(x=a, color='purple', linestyle='--', linewidth=1.5, 
                      alpha=0.7, label=f'x = {a}')
            ax.axvline(x=b, color='purple', linestyle='--', linewidth=1.5,
                      alpha=0.7, label=f'x = {b}')
            
            # Ejes
            ax.axhline(y=0, color='k', linewidth=0.8)
            ax.axvline(x=0, color='k', linewidth=0.5)
            ax.grid(True, alpha=0.3)
            
            # Etiquetas
            ax.set_xlabel('x', fontsize=12, fontweight='bold')
            ax.set_ylabel('f(x)', fontsize=12, fontweight='bold')
            
            title = f'∫[{a}→{b}] f(x)dx'
            if area_value is not None:
                title += f' = {area_value:.4f}'
            ax.set_title(title, fontsize=14, fontweight='bold')
            
            ax.legend(loc='best', fontsize=10)
            
            plt.tight_layout()

            # Guardar con nombre descriptivo
            func_name = sanitize_filename(str(expr))
            filename = get_plot_path(f'integral_definida_{func_name}_de_{a}_a_{b}.png')
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            plt.close()

            # Abrir en navegador
            open_plot_in_browser(filename)

            return filename
            
        except Exception as e:
            return None
