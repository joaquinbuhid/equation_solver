"""Solucionador de límites con gráficas"""
import sympy as sp
from steps.step_recorder import StepRecorder
import matplotlib.pyplot as plt
import numpy as np
from utils.plot_helper import get_plot_path, sanitize_filename, open_plot_in_browser

class LimitSolver:
    """Calcula límites paso a paso con visualización"""
    
    def solve(self, expression_str, variable='x', point='0', direction=None):
        """Calcula un límite y genera gráfica"""
        recorder = StepRecorder()
        
        try:
            var = sp.Symbol(variable)
            expr = sp.sympify(expression_str.replace('^', '**'))
            
            # Procesar punto
            if point.lower() in ['inf', 'infinito', 'infinity']:
                limit_point = sp.oo
                point_str = '∞'
            elif point.lower() in ['-inf', '-infinito', '-infinity']:
                limit_point = -sp.oo
                point_str = '-∞'
            else:
                limit_point = sp.sympify(point)
                point_str = str(limit_point)
            
            # Paso 1: Límite a calcular
            dir_symbol = '⁺' if direction == '+' else '⁻' if direction == '-' else ''
            recorder.add_step(
                "📝 Límite a calcular",
                f"lim(x→{point_str}{dir_symbol}) {expr}",
                f"Calcularemos el límite cuando x tiende a {point_str}"
            )
            
            # Paso 2: Sustitución directa (si no es infinito)
            if limit_point not in [sp.oo, -sp.oo]:
                try:
                    direct_sub = expr.subs(var, limit_point)
                    recorder.add_step(
                        "🔍 Sustitución directa",
                        f"f({point_str}) = {direct_sub}",
                        "Intentamos sustituir el valor directamente"
                    )
                    
                    if str(direct_sub) == 'nan' or 'zoo' in str(direct_sub):
                        recorder.add_step(
                            "⚠️ Forma indeterminada",
                            "Se obtiene 0/0 o ∞/∞",
                            "Necesitamos usar técnicas especiales (factorización, L'Hôpital, etc.)"
                        )
                except:
                    pass
            
            # Calcular límite
            recorder.add_step(
                "🔬 Calculando límite",
                "Aplicando técnicas analíticas...",
                "SymPy usa métodos avanzados (factorización, L'Hôpital, series, etc.)"
            )
            
            # Calcular según dirección
            if direction == '+':
                limit_result = sp.limit(expr, var, limit_point, '+')
            elif direction == '-':
                limit_result = sp.limit(expr, var, limit_point, '-')
            else:
                limit_result = sp.limit(expr, var, limit_point)
            
            # Resultado
            recorder.add_step(
                "🎯 Resultado",
                f"lim(x→{point_str}{dir_symbol}) {expr} = {limit_result}",
                "Este es el valor del límite"
            )
            
            # Interpretación
            if limit_result == sp.oo:
                interp = "El límite es +∞ (la función crece sin límite)"
            elif limit_result == -sp.oo:
                interp = "El límite es -∞ (la función decrece sin límite)"
            elif limit_result == sp.nan:
                interp = "El límite no existe"
            else:
                interp = f"El límite es {limit_result} (valor finito)"
            
            recorder.add_step(
                "💡 Interpretación",
                interp,
                "Significado del resultado"
            )
            
            # Límites laterales si es bilateral y punto finito
            if direction is None and limit_point not in [sp.oo, -sp.oo]:
                try:
                    lim_right = sp.limit(expr, var, limit_point, '+')
                    lim_left = sp.limit(expr, var, limit_point, '-')
                    
                    recorder.add_step(
                        "📐 Límites laterales",
                        f"Por derecha: lim(x→{point_str}⁺) = {lim_right}\n"
                        f"Por izquierda: lim(x→{point_str}⁻) = {lim_left}",
                        "Verificamos ambos lados"
                    )
                    
                    if lim_right == lim_left:
                        recorder.add_step(
                            "✅ Límite existe",
                            f"{lim_right} = {lim_left}",
                            "Los límites laterales coinciden"
                        )
                    else:
                        recorder.add_step(
                            "❌ Límite no existe",
                            f"{lim_right} ≠ {lim_left}",
                            "Los límites laterales son diferentes"
                        )
                except:
                    pass
            
            # Generar gráfica
            graph_file = None
            try:
                graph_file = self._plot_limit(expr, var, limit_point, limit_result, direction)
                if graph_file:
                    recorder.add_step(
                        "📊 Gráfica generada",
                        f"Visualización guardada",
                        "La gráfica muestra el comportamiento de la función cerca del punto"
                    )
            except Exception as e:
                pass
            
            return {
                'limit': limit_result,
                'original': expr,
                'point': limit_point,
                'steps': recorder.get_steps(),
                'graph': graph_file
            }
            
        except Exception as e:
            raise ValueError(f"Error: {e}")
    
    def _plot_limit(self, expr, var, point, limit_result, direction):
        """Genera gráfica del límite"""
        try:
            # Convertir a función numpy
            f = sp.lambdify(var, expr, modules=['numpy', 'sympy'])
            
            # Determinar rango
            if point == sp.oo:
                x_min, x_max = 0, 20
                point_val = None
            elif point == -sp.oo:
                x_min, x_max = -20, 0
                point_val = None
            else:
                point_val = float(point)
                x_min = point_val - 5
                x_max = point_val + 5
            
            # Crear puntos para graficar
            if direction == '+' and point_val is not None:
                # Solo derecha
                x = np.linspace(point_val + 0.001, x_max, 500)
            elif direction == '-' and point_val is not None:
                # Solo izquierda
                x = np.linspace(x_min, point_val - 0.001, 500)
            elif point_val is not None:
                # Bilateral - evitar el punto
                x1 = np.linspace(x_min, point_val - 0.001, 250)
                x2 = np.linspace(point_val + 0.001, x_max, 250)
                x = np.concatenate([x1, x2])
            else:
                x = np.linspace(x_min, x_max, 500)
            
            # Evaluar función
            try:
                y = np.array([float(f(xi)) for xi in x])
            except:
                return None
            
            # Crear figura
            fig, ax = plt.subplots(figsize=(10, 6))
            
            # Graficar función
            ax.plot(x, y, 'b-', linewidth=2, label=f'f(x) = {expr}')
            
            # Línea vertical en el punto
            if point_val is not None:
                ax.axvline(x=point_val, color='red', linestyle='--', linewidth=1.5, 
                          alpha=0.7, label=f'x = {point_val}')
            
            # Marcar el límite si es finito
            if limit_result.is_finite and point_val is not None:
                limit_val = float(limit_result)
                ax.axhline(y=limit_val, color='green', linestyle='--', linewidth=1.5,
                          alpha=0.7, label=f'Límite = {limit_val:.3f}')
                
                # Punto del límite
                ax.plot(point_val, limit_val, 'go', markersize=12, 
                       markeredgecolor='darkgreen', markeredgewidth=2,
                       label=f'({point_val}, {limit_val:.3f})')
            
            # Ejes
            ax.axhline(y=0, color='k', linewidth=0.5)
            ax.axvline(x=0, color='k', linewidth=0.5)
            ax.grid(True, alpha=0.3)
            
            # Etiquetas
            ax.set_xlabel('x', fontsize=12, fontweight='bold')
            ax.set_ylabel('f(x)', fontsize=12, fontweight='bold')
            
            # Título
            dir_text = ' (derecha)' if direction == '+' else ' (izquierda)' if direction == '-' else ''
            point_text = '∞' if point == sp.oo else '-∞' if point == -sp.oo else str(point)
            ax.set_title(f'Límite cuando x→{point_text}{dir_text}', 
                        fontsize=14, fontweight='bold')
            
            ax.legend(loc='best', fontsize=10)
            
            # Ajustar límites del eje y
            y_finite = y[np.isfinite(y)]
            if len(y_finite) > 0:
                y_min, y_max = np.percentile(y_finite, [5, 95])
                margin = (y_max - y_min) * 0.2
                ax.set_ylim(y_min - margin, y_max + margin)
            
            plt.tight_layout()

            # Guardar con nombre descriptivo
            func_name = sanitize_filename(str(expr))
            point_str = 'inf' if point == sp.oo else 'minf' if point == -sp.oo else str(point)
            direction_str = f"_{direction}" if direction else ""
            filename = get_plot_path(f'limite_{func_name}_x_hacia_{point_str}{direction_str}.png')
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            plt.close()

            # Abrir en navegador
            open_plot_in_browser(filename)

            return filename
            
        except Exception as e:
            return None
