"""Solucionador para ecuaciones no lineales y mixtas"""
import sympy as sp
from steps.step_recorder import StepRecorder
from graphs.plotter import EquationPlotter

class NonlinearSolver:
    def __init__(self):
        self.plotter = EquationPlotter()
    
    def solve(self, left_expr, right_expr, variables) -> dict:
        recorder = StepRecorder()
        var = list(variables)[0] if variables else sp.Symbol('x')
        
        equation = sp.Eq(left_expr, right_expr)
        recorder.add_step(
            "📝 Ecuación no lineal",
            str(equation),
            "Esta es una ecuación que combina diferentes tipos de funciones o es muy compleja"
        )
        
        expr = left_expr - right_expr
        recorder.add_step(
            "➡️ Reorganizar",
            f"{expr} = 0",
            "Pasamos todo al lado izquierdo"
        )
        
        # Identificar componentes
        components = []
        if any(isinstance(arg, sp.sin) for arg in sp.preorder_traversal(expr)):
            components.append("trigonométrica (seno)")
        if any(isinstance(arg, sp.cos) for arg in sp.preorder_traversal(expr)):
            components.append("trigonométrica (coseno)")
        if any(isinstance(arg, sp.Pow) for arg in sp.preorder_traversal(expr)):
            components.append("polinomial")
        if any(isinstance(arg, sp.exp) for arg in sp.preorder_traversal(expr)):
            components.append("exponencial")
        
        if components:
            recorder.add_step(
                "🔍 Componentes identificados",
                "\n".join(f"• {comp}" for comp in components),
                "Esta ecuación es una combinación de diferentes tipos de funciones"
            )
        
        recorder.add_step(
            "🎓 Sobre ecuaciones no lineales",
            "Las ecuaciones no lineales pueden tener múltiples soluciones o ninguna",
            "Estas ecuaciones generalmente requieren:\n"
            "• Métodos numéricos (Newton-Raphson, bisección, etc.)\n"
            "• Análisis gráfico\n"
            "• Aproximaciones sucesivas"
        )
        
        solutions = []
        
        try:
            recorder.add_step(
                "🔬 Intentando resolver",
                "Usando métodos algebraicos de SymPy",
                "Intentamos encontrar soluciones exactas o aproximadas"
            )
            
            solutions = sp.solve(expr, var)
            
            if solutions:
                recorder.add_step(
                    "✅ Soluciones encontradas",
                    f"Se encontraron {len(solutions)} solución(es)",
                    "SymPy pudo encontrar soluciones algebraicas"
                )
                
                for i, sol in enumerate(solutions[:10], 1):
                    recorder.add_step(
                        f"🎯 Solución {i}",
                        f"{var} = {sol}",
                        "Forma exacta"
                    )
                    
                    try:
                        # Intentar evaluar
                        val = complex(sol.evalf())
                        
                        if val.imag == 0:
                            recorder.add_step(
                                f"🔢 Decimal {i}",
                                f"{var} ≈ {val.real:.6f}",
                                "Aproximación decimal (solución real)"
                            )
                        else:
                            recorder.add_step(
                                f"🔢 Compleja {i}",
                                f"{var} ≈ {val.real:.4f} + {val.imag:.4f}i",
                                "Solución compleja"
                            )
                    except:
                        recorder.add_step(
                            f"⚠️ Solución {i}",
                            "No se pudo evaluar numéricamente",
                            "La solución es muy compleja o simbólica"
                        )
            else:
                recorder.add_step(
                    "⚠️ Sin soluciones algebraicas",
                    "No se encontraron soluciones exactas",
                    "Esto no significa que no haya soluciones, solo que no se pueden expresar algebraicamente"
                )
                
                recorder.add_step(
                    "💡 Sugerencia",
                    "Observa la gráfica generada",
                    "La gráfica puede ayudarte a:\n"
                    "• Visualizar dónde la función cruza el eje X\n"
                    "• Estimar valores aproximados de las soluciones\n"
                    "• Entender el comportamiento de la función"
                )
        
        except Exception as e:
            recorder.add_step(
                "❌ No se pudo resolver",
                str(e),
                "La ecuación es demasiado compleja para resolver algebraicamente"
            )
            
            recorder.add_step(
                "🔧 Métodos alternativos",
                "Para resolver esta ecuación, considera:\n"
                "1. Métodos numéricos (con calculadora científica)\n"
                "2. Software especializado (GeoGebra, Wolfram Alpha)\n"
                "3. Aproximación gráfica",
                "Las ecuaciones muy complejas a menudo requieren herramientas especializadas"
            )
        
        # Gráfica
        try:
            graph_file = self.plotter.plot_equation(left_expr, right_expr, solutions, var, 'nonlinear')
            
            if graph_file:
                recorder.add_step(
                    "📊 Gráfica generada",
                    f"Archivo: {graph_file}",
                    "Revisa la gráfica para visualizar las soluciones"
                )
        except:
            graph_file = None
        
        return {
            'solutions': solutions[:10] if solutions else [],
            'steps': recorder.get_steps(),
            'variable': var,
            'graph': graph_file
        }
