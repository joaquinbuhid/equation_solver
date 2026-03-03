"""Solucionador de ecuaciones complejas"""
import sympy as sp
from steps.step_recorder import StepRecorder
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import os
from utils.plot_helper import get_plot_path, sanitize_filename, open_plot_in_browser

class ComplexSolver:
    """Resuelve ecuaciones que involucran números complejos"""

    def __init__(self):
        # Mantener por compatibilidad, pero se usará get_plot_path
        self.output_dir = "output"
        os.makedirs(self.output_dir, exist_ok=True)

    def solve(self, left_expr, right_expr, variables) -> dict:
        """Resuelve ecuación con posibles soluciones complejas"""
        recorder = StepRecorder()
        var = list(variables)[0] if variables else sp.Symbol('x')

        equation = sp.Eq(left_expr, right_expr)
        recorder.add_step(
            "📝 Ecuación original",
            str(equation),
            "Resolveremos esta ecuación buscando todas las soluciones (reales y complejas)"
        )

        # Reorganizar
        expr = left_expr - right_expr
        recorder.add_step(
            "➡️ Forma estándar",
            f"{expr} = 0",
            "Movemos todo al lado izquierdo"
        )

        try:
            # Resolver con sympy (incluye soluciones complejas)
            solutions = sp.solve(expr, var)

            if not solutions:
                recorder.add_step(
                    "⚠️ Sin soluciones",
                    "No se encontraron soluciones",
                    "La ecuación no tiene soluciones en los números complejos"
                )
                return {
                    'solutions': [],
                    'steps': recorder.get_steps(),
                    'variable': var,
                    'graph': None
                }

            # Separar soluciones reales y complejas
            real_sols = []
            complex_sols = []

            for sol in solutions:
                try:
                    # Intentar evaluar como complejo
                    val = complex(sol.evalf())

                    if abs(val.imag) < 1e-10:  # Es esencialmente real
                        real_sols.append((sol, val.real))
                    else:  # Es complejo
                        complex_sols.append((sol, val))
                except:
                    # Si no se puede evaluar, asumir que es simbólico
                    real_sols.append((sol, None))

            # Mostrar soluciones reales
            if real_sols:
                recorder.add_step(
                    "✅ Soluciones reales",
                    f"Se encontraron {len(real_sols)} solución(es) real(es)",
                    "Estos son los valores reales que satisfacen la ecuación"
                )

                for i, (sol, val) in enumerate(real_sols, 1):
                    if val is not None:
                        recorder.add_step(
                            f"🎯 Solución real {i}",
                            f"{var} = {sol}\n≈ {val:.6f}",
                            "Solución exacta y aproximación decimal"
                        )
                    else:
                        recorder.add_step(
                            f"🎯 Solución real {i}",
                            f"{var} = {sol}",
                            "Solución exacta (forma simbólica)"
                        )

            # Mostrar soluciones complejas
            if complex_sols:
                recorder.add_step(
                    "🌀 Soluciones complejas",
                    f"Se encontraron {len(complex_sols)} solución(es) compleja(s)",
                    "Los números complejos tienen forma a + bi, donde i = √(-1)"
                )

                for i, (sol, val) in enumerate(complex_sols, 1):
                    # Separar parte real e imaginaria
                    real_part = val.real
                    imag_part = val.imag

                    # Formatear
                    if real_part == 0:
                        complex_str = f"{imag_part:.6f}i"
                    elif imag_part >= 0:
                        complex_str = f"{real_part:.6f} + {imag_part:.6f}i"
                    else:
                        complex_str = f"{real_part:.6f} - {abs(imag_part):.6f}i"

                    recorder.add_step(
                        f"🌀 Solución compleja {i}",
                        f"{var} = {sol}\n≈ {complex_str}",
                        f"Parte real: {real_part:.6f}, Parte imaginaria: {imag_part:.6f}"
                    )

                    # Calcular magnitud y ángulo
                    magnitude = abs(val)
                    angle = np.angle(val)
                    angle_deg = np.degrees(angle)

                    recorder.add_step(
                        f"📐 Forma polar {i}",
                        f"|z| = {magnitude:.6f}\nθ = {angle:.6f} rad ≈ {angle_deg:.2f}°",
                        "En forma polar: z = |z| * e^(iθ) = |z| * (cos(θ) + i*sin(θ))"
                    )

            # Generar visualización para números complejos
            graph_file = None
            if complex_sols:
                graph_file = self._plot_complex_solutions(
                    real_sols + complex_sols,
                    var,
                    expr
                )

                if graph_file:
                    recorder.add_step(
                        "📊 Visualización",
                        f"Plano complejo generado: {graph_file}",
                        "Las soluciones están representadas en el plano complejo (eje real horizontal, eje imaginario vertical)"
                    )

            # Explicación sobre números complejos
            if complex_sols:
                recorder.add_step(
                    "💡 Sobre números complejos",
                    "Los números complejos extienden los números reales",
                    "Un número complejo z = a + bi tiene:\n"
                    "• Parte real: Re(z) = a\n"
                    "• Parte imaginaria: Im(z) = b\n"
                    "• Magnitud: |z| = √(a² + b²)\n"
                    "• Argumento: arg(z) = arctan(b/a)\n"
                    "• i es la unidad imaginaria: i² = -1"
                )

            all_solutions = [sol for sol, _ in real_sols] + [sol for sol, _ in complex_sols]

            return {
                'solutions': all_solutions,
                'real_solutions': [sol for sol, _ in real_sols],
                'complex_solutions': [sol for sol, _ in complex_sols],
                'steps': recorder.get_steps(),
                'variable': var,
                'graph': graph_file
            }

        except Exception as e:
            recorder.add_step(
                "❌ Error en la resolución",
                str(e),
                "No se pudo resolver la ecuación. Puede ser demasiado compleja o no tener soluciones"
            )
            return {
                'solutions': [],
                'steps': recorder.get_steps(),
                'variable': var,
                'graph': None
            }

    def _plot_complex_solutions(self, solutions, var, expr=None):
        """Grafica soluciones en el plano complejo"""
        try:
            fig, ax = plt.subplots(figsize=(10, 10))

            # Extraer valores complejos
            complex_values = []
            for sol, val in solutions:
                if val is not None:
                    if isinstance(val, complex):
                        complex_values.append(val)
                    else:  # Es real
                        complex_values.append(complex(val, 0))

            if not complex_values:
                return None

            # Plotear soluciones
            for i, z in enumerate(complex_values, 1):
                # Punto
                ax.plot(z.real, z.imag, 'ro', markersize=10, zorder=5)

                # Etiqueta
                label = f"z{i}"
                ax.annotate(
                    label,
                    (z.real, z.imag),
                    xytext=(10, 10),
                    textcoords='offset points',
                    fontsize=12,
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7)
                )

                # Vector desde el origen
                ax.arrow(
                    0, 0, z.real, z.imag,
                    head_width=0.1,
                    head_length=0.1,
                    fc='blue',
                    ec='blue',
                    alpha=0.5,
                    length_includes_head=True
                )

                # Círculo de magnitud
                magnitude = abs(z)
                circle = Circle(
                    (0, 0),
                    magnitude,
                    fill=False,
                    linestyle='--',
                    color='gray',
                    alpha=0.3
                )
                ax.add_patch(circle)

            # Configurar ejes
            ax.axhline(y=0, color='k', linewidth=0.5)
            ax.axvline(x=0, color='k', linewidth=0.5)
            ax.grid(True, alpha=0.3)

            # Ajustar límites
            max_real = max(abs(z.real) for z in complex_values)
            max_imag = max(abs(z.imag) for z in complex_values)
            max_val = max(max_real, max_imag) * 1.2

            ax.set_xlim(-max_val, max_val)
            ax.set_ylim(-max_val, max_val)

            ax.set_xlabel('Parte Real', fontsize=12)
            ax.set_ylabel('Parte Imaginaria', fontsize=12)
            ax.set_title('Soluciones en el Plano Complejo', fontsize=14, fontweight='bold')
            ax.set_aspect('equal')

            # Guardar con nombre descriptivo
            if expr is not None:
                expr_name = sanitize_filename(str(expr))
                filename = get_plot_path(f'soluciones_complejas_{expr_name}_{var}.png')
            else:
                filename = get_plot_path(f'soluciones_complejas_{var}.png')
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            plt.close()

            # Abrir en navegador
            open_plot_in_browser(filename)

            return filename

        except Exception as e:
            print(f"Error al graficar: {e}")
            return None
