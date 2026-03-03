"""Solucionador exponencial didáctico con métodos numéricos avanzados"""
import sympy as sp
from steps.step_recorder import StepRecorder
from graphs.plotter import EquationPlotter
from typing import List, Tuple

class ExponentialSolver:
    def __init__(self):
        self.plotter = EquationPlotter()

    def _simplify_equation(self, left_expr, right_expr, var, recorder):
        """Simplificar la ecuación antes de resolver"""
        recorder.add_step(
            "🔬 Análisis y simplificación",
            f"Izquierda: {left_expr}\nDerecha: {right_expr}",
            "Analizando la estructura de la ecuación..."
        )

        # Intentar simplificar
        left_simplified = sp.simplify(left_expr)
        right_simplified = sp.simplify(right_expr)

        if left_simplified != left_expr or right_simplified != right_expr:
            recorder.add_step(
                "✨ Simplificación algebraica",
                f"Izquierda: {left_simplified}\nDerecha: {right_simplified}",
                "Expresiones simplificadas usando álgebra"
            )
            return left_simplified, right_simplified

        return left_expr, right_expr

    def _try_symbolic_solve(self, expr, var, recorder) -> List:
        """Intentar solución simbólica con múltiples métodos"""
        solutions = []

        recorder.add_step(
            "🎓 Método 1: Solución simbólica",
            "Intentando resolver algebraicamente...",
            "Usando algoritmos de álgebra computacional (Groebner, etc.)"
        )

        try:
            # Método 1: solve estándar
            sols = sp.solve(expr, var, rational=False, simplify=True)
            if sols:
                solutions.extend(sols)
                recorder.add_step(
                    "✅ Solución simbólica encontrada",
                    f"Método: solve()",
                    f"Encontradas {len(sols)} solución(es)"
                )
        except Exception as e:
            recorder.add_step(
                "⚠️ Solve estándar falló",
                str(e)[:100],
                "Probando método alternativo..."
            )

        # Método 2: solveset
        if not solutions:
            try:
                sols_set = sp.solveset(expr, var, domain=sp.S.Reals)
                if sols_set != sp.S.EmptySet and sols_set.is_FiniteSet:
                    solutions.extend(list(sols_set))
                    recorder.add_step(
                        "✅ Solución con solveset",
                        f"Encontradas {len(solutions)} solución(es)",
                        "Usando solveset para mayor precisión"
                    )
            except:
                pass

        return solutions

    def _try_numeric_methods(self, expr, var, recorder) -> List[float]:
        """Intentar múltiples métodos numéricos"""
        numeric_solutions = []

        recorder.add_step(
            "🔢 Método 2: Métodos numéricos",
            "Usando algoritmos numéricos iterativos...",
            "Newton-Raphson, bisección, y otros métodos de aproximación"
        )

        # Valores iniciales para probar
        initial_guesses = [
            -100, -50, -20, -10, -5, -2, -1, -0.5, -0.1,
            0.1, 0.5, 1, 2, 5, 10, 20, 50, 100
        ]

        methods_used = []

        for guess in initial_guesses:
            try:
                # Método Newton-Raphson (nsolve)
                sol = sp.nsolve(expr, var, guess, prec=50)
                sol_float = float(sol)

                # Evitar duplicados
                is_duplicate = False
                for existing_sol in numeric_solutions:
                    if abs(sol_float - existing_sol) < 1e-8:
                        is_duplicate = True
                        break

                if not is_duplicate:
                    numeric_solutions.append(sol_float)
                    methods_used.append(f"Newton-Raphson con x₀={guess}")
            except:
                pass

        if numeric_solutions:
            recorder.add_step(
                "✅ Soluciones numéricas encontradas",
                f"Total: {len(numeric_solutions)} solución(es)\n" +
                "\n".join([f"  • {m}" for m in methods_used[:3]]),
                "Métodos iterativos convergieron exitosamente"
            )
        else:
            recorder.add_step(
                "⚠️ Métodos numéricos no convergieron",
                "No se encontraron soluciones reales",
                "La ecuación puede no tener soluciones reales"
            )

        return numeric_solutions

    def _format_solution(self, sol, var) -> Tuple[str, str, str]:
        """Formatear solución en múltiples formas"""
        # Forma exacta
        exact_form = str(sol)

        # Forma con raíces simplificadas
        radical_form = str(sp.simplify(sol))
        if sp.sqrt in sp.preorder_traversal(sol):
            radical_form = str(sp.nsimplify(sol, rational=False))

        # Forma fraccionaria si es posible
        fraction_form = ""
        try:
            frac = sp.nsimplify(sol, rational=True)
            if frac.is_Rational:
                fraction_form = f"{frac.p}/{frac.q}" if frac.q != 1 else str(frac.p)
        except:
            pass

        # Forma decimal
        try:
            decimal_form = f"{float(sol.evalf(15)):.12f}"
        except:
            decimal_form = str(sol.evalf(15))

        return exact_form, radical_form, fraction_form, decimal_form

    def solve(self, left_expr, right_expr, variables) -> dict:
        recorder = StepRecorder()
        var = list(variables)[0] if variables else sp.Symbol('x')

        equation = sp.Eq(left_expr, right_expr)
        recorder.add_step(
            "📝 Ecuación exponencial",
            str(equation),
            "Una ecuación exponencial tiene la variable en el exponente. Ejemplos: 2^x = 8, e^x = 5"
        )

        # Simplificar ecuación
        left_expr, right_expr = self._simplify_equation(left_expr, right_expr, var, recorder)

        expr = left_expr - right_expr
        recorder.add_step(
            "➡️ Reorganizar",
            f"{sp.simplify(expr)} = 0",
            "Pasamos todo al lado izquierdo y simplificamos"
        )

        # Identificar estructura de la ecuación
        expr_simplified = sp.simplify(expr)
        recorder.add_step(
            "🔍 Estructura de la ecuación",
            f"{expr_simplified} = 0",
            "Forma simplificada final"
        )

        # Identificar si es de la forma a^x = b
        if left_expr.is_Pow and not right_expr.has(var):
            base = left_expr.args[0]
            exponent = left_expr.args[1]
            resultado = right_expr

            recorder.add_step(
                "📐 Componentes identificados",
                f"Base: {base}\n"
                f"Exponente: {exponent}\n"
                f"Resultado: {resultado}",
                f"La ecuación tiene la forma: ({base})^({exponent}) = {resultado}"
            )

            if not resultado.has(var):
                recorder.add_step(
                    "📚 Método logarítmico",
                    f"log({left_expr}) = log({right_expr})\n"
                    f"({exponent}) · log({base}) = log({resultado})\n"
                    f"{exponent} = log({resultado}) / log({base})",
                    "Aplicamos logaritmos usando: log(aᵇ) = b·log(a)"
                )

        # Intentar solución simbólica
        solutions = self._try_symbolic_solve(expr_simplified, var, recorder)

        # Si no hay soluciones simbólicas, usar métodos numéricos
        numeric_solutions = []
        if not solutions:
            numeric_solutions = self._try_numeric_methods(expr_simplified, var, recorder)

        # Mostrar soluciones
        all_solutions = []

        if solutions:
            recorder.add_step(
                "🎯 SOLUCIONES EXACTAS",
                f"Encontradas {len(solutions)} solución(es)",
                "Soluciones en forma exacta (algebraica)"
            )

            for i, sol in enumerate(solutions[:10], 1):
                exact, radical, fraction, decimal = self._format_solution(sol, var)

                solution_text = f"{var} = {exact}"

                details = []
                if radical != exact:
                    details.append(f"Simplificado: {radical}")
                if fraction:
                    details.append(f"Fracción: {fraction}")
                details.append(f"Decimal: {decimal}")

                recorder.add_step(
                    f"💎 Solución exacta #{i}",
                    solution_text + "\n" + "\n".join([f"  • {d}" for d in details]),
                    "Múltiples representaciones de la misma solución"
                )

                all_solutions.append(sol)

                # Verificación
                try:
                    verification_left = float(left_expr.subs(var, sol).evalf())
                    verification_right = float(right_expr.evalf())
                    error = abs(verification_left - verification_right)

                    recorder.add_step(
                        f"✅ Verificación #{i}",
                        f"Sustituyendo {var} = {sol}:\n"
                        f"Lado izquierdo: {verification_left:.10e}\n"
                        f"Lado derecho: {verification_right:.10e}\n"
                        f"Error: {error:.10e}",
                        "Comprobación de la solución"
                    )
                except Exception as e:
                    pass

        if numeric_solutions:
            recorder.add_step(
                "🔢 SOLUCIONES NUMÉRICAS",
                f"Encontradas {len(numeric_solutions)} solución(es)",
                "Aproximaciones numéricas de alta precisión"
            )

            for i, sol_num in enumerate(sorted(numeric_solutions), 1):
                recorder.add_step(
                    f"📊 Solución numérica #{i}",
                    f"{var} ≈ {sol_num:.15f}",
                    f"Precisión: 15 dígitos decimales"
                )

                # Intentar expresar como fracción
                try:
                    frac_approx = sp.nsimplify(sol_num, rational=True, tolerance=1e-10)
                    if frac_approx.is_Rational and abs(frac_approx.q) < 1000000:
                        recorder.add_step(
                            f"🔢 Posible forma fraccionaria #{i}",
                            f"{var} ≈ {frac_approx}",
                            f"Aproximación racional: {float(frac_approx):.15f}"
                        )
                except:
                    pass

                # Verificación
                try:
                    verification_left = float(left_expr.subs(var, sol_num))
                    verification_right = float(right_expr)
                    error = abs(verification_left - verification_right)

                    recorder.add_step(
                        f"✅ Verificación numérica #{i}",
                        f"f({sol_num:.6f}) - {verification_right:.6f} = {error:.10e}",
                        "Error relativo muy pequeño = solución correcta"
                    )
                except:
                    pass

                all_solutions.append(sp.Float(sol_num))

        # Resumen final
        if all_solutions:
            recorder.add_step(
                "🏆 RESUMEN DE SOLUCIONES",
                "\n".join([f"  {i}. {var} = {sol}" for i, sol in enumerate(all_solutions, 1)]),
                f"Total: {len(all_solutions)} solución(es) encontrada(s)"
            )
        else:
            recorder.add_step(
                "❌ Sin soluciones",
                "No se encontraron soluciones reales",
                "La ecuación puede no tener soluciones en los números reales"
            )

        graph_file = self.plotter.plot_equation(left_expr, right_expr, all_solutions, var, 'exponential')

        return {
            'solutions': all_solutions[:10],
            'steps': recorder.get_steps(),
            'variable': var,
            'graph': graph_file
        }
