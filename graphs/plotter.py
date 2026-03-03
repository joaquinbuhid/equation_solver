"""Graficador de ecuaciones"""
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
from typing import List, Optional
from utils.config import config
from utils.logger import logger
from utils.plot_helper import sanitize_filename, open_plot_in_browser

class EquationPlotter:
    """Genera gráficas de ecuaciones"""

    def plot_equation(self, left_expr: sp.Expr, right_expr: sp.Expr,
                     solutions: List, var: sp.Symbol, eq_type: str) -> Optional[str]:
        """
        Grafica la ecuación y sus soluciones

        Args:
            left_expr: Expresión izquierda
            right_expr: Expresión derecha
            solutions: Lista de soluciones
            var: Variable de la ecuación
            eq_type: Tipo de ecuación

        Returns:
            Ruta al archivo de gráfica o None si falló
        """
        try:
            # Convertir a función numpy
            expr = left_expr - right_expr
            func = sp.lambdify(var, expr, 'numpy')

            # Determinar rango basado en soluciones (usando config)
            padding = config.range_padding
            if solutions and len(solutions) > 0:
                real_sols = [float(sol.evalf()) for sol in solutions if sol.is_real]
                if real_sols:
                    x_min = min(real_sols) - padding
                    x_max = max(real_sols) + padding
                else:
                    x_min, x_max = -10, 10
            else:
                x_min, x_max = -10, 10

            # Generar puntos (usando config)
            x = np.linspace(x_min, x_max, config.num_points)

            try:
                y = func(x)
            except (ValueError, TypeError, ZeroDivisionError) as e:
                logger.warning(f"No se pudo evaluar función para graficar: {e}")
                return None

            # Crear gráfica (usando config)
            plt.figure(figsize=config.figsize)
            plt.plot(x, y, 'b-', linewidth=2, label=f'{left_expr} - ({right_expr})')
            plt.axhline(y=0, color='k', linestyle='--', linewidth=0.5)
            plt.axvline(x=0, color='k', linestyle='--', linewidth=0.5)
            plt.grid(True, alpha=0.3)
            
            # Marcar soluciones
            if solutions:
                for i, sol in enumerate(solutions):
                    if sol.is_real:
                        x_sol = float(sol.evalf())
                        if x_min <= x_sol <= x_max:
                            plt.plot(x_sol, 0, 'ro', markersize=10, 
                                   label=f'{var} = {sol}')
                            plt.annotate(f'{var}={float(sol.evalf()):.3f}',
                                       xy=(x_sol, 0),
                                       xytext=(x_sol, func(x_sol)/10),
                                       fontsize=10,
                                       ha='center')
            
            plt.xlabel(f'{var}', fontsize=12)
            plt.ylabel('f(x)', fontsize=12)
            plt.title(f'Gráfica: {left_expr} = {right_expr}', fontsize=14, fontweight='bold')
            plt.legend(fontsize=10)
            plt.tight_layout()

            # Guardar en directorio output/graphs con nombre descriptivo
            import os
            output_dir = 'output/graphs'
            os.makedirs(output_dir, exist_ok=True)
            eq_name = sanitize_filename(f"{left_expr}_igual_{right_expr}")
            filename = os.path.join(output_dir, f'ecuacion_{eq_name}_{eq_type}.png')
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            plt.close()

            # Abrir en navegador
            open_plot_in_browser(filename)

            return filename
            
        except Exception as e:
            print(f"No se pudo graficar: {e}")
            return None
