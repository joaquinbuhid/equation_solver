"""Solucionador trigonométrico corregido"""
import sympy as sp
from steps.step_recorder import StepRecorder
from graphs.plotter import EquationPlotter

class TrigonometricSolver:
    def __init__(self):
        self.plotter = EquationPlotter()
    
    def solve(self, left_expr, right_expr, variables) -> dict:
        recorder = StepRecorder()
        var = list(variables)[0] if variables else sp.Symbol('x')
        
        equation = sp.Eq(left_expr, right_expr)
        recorder.add_step(
            "📝 Ecuación trigonométrica",
            str(equation),
            "Las ecuaciones trigonométricas contienen funciones como sin, cos, tan"
        )
        
        expr = left_expr - right_expr
        recorder.add_step(
            "➡️ Reorganizar",
            f"{expr} = 0",
            "Pasamos todo al lado izquierdo"
        )
        
        # Identificar la función trigonométrica
        trig_func = None
        trig_type = ""
        
        if any(isinstance(arg, sp.sin) for arg in sp.preorder_traversal(left_expr)):
            trig_func = "seno"
            trig_type = "sin"
            recorder.add_step(
                "🔍 Función identificada",
                "sin(x)",
                "Esta ecuación usa la función seno.\n"
                "Recordatorio: sin(x) oscila entre -1 y 1"
            )
        elif any(isinstance(arg, sp.cos) for arg in sp.preorder_traversal(left_expr)):
            trig_func = "coseno"
            trig_type = "cos"
            recorder.add_step(
                "🔍 Función identificada",
                "cos(x)",
                "Esta ecuación usa la función coseno.\n"
                "Recordatorio: cos(x) oscila entre -1 y 1"
            )
        elif any(isinstance(arg, sp.tan) for arg in sp.preorder_traversal(left_expr)):
            trig_func = "tangente"
            trig_type = "tan"
            recorder.add_step(
                "🔍 Función identificada",
                "tan(x)",
                "Esta ecuación usa la función tangente.\n"
                "Recordatorio: tan(x) tiene período π y no está definida en π/2 + nπ"
            )
        else:
            recorder.add_step(
                "🔍 Ecuación mixta",
                "Combinación de funciones",
                "Esta ecuación combina funciones trigonométricas con otras operaciones"
            )
        
        # Inicializar lista de soluciones
        principal_solutions = []
        solutions = []
        
        try:
            # Intentar resolver
            recorder.add_step(
                "🔬 Método de solución",
                "Resolución algebraica/numérica",
                "Intentamos resolver la ecuación usando métodos algebraicos y numéricos"
            )
            
            solutions = sp.solve(expr, var)
            
            # Verificar que tengamos soluciones
            if not solutions:
                recorder.add_step(
                    "⚠️ Sin soluciones analíticas",
                    "No se encontraron soluciones algebraicas",
                    "Esta ecuación puede requerir métodos numéricos avanzados"
                )
                principal_solutions = []
            else:
                # Filtrar soluciones al intervalo principal
                for sol in solutions:
                    try:
                        val = complex(sol.evalf())
                        
                        # Si es real y está en un rango razonable
                        if val.imag == 0 and -20 <= val.real <= 20:
                            principal_solutions.append(sol)
                        elif val.imag == 0:
                            # Incluir algunas soluciones fuera del rango
                            if len(principal_solutions) < 5:
                                principal_solutions.append(sol)
                    except:
                        # Si no se puede evaluar, incluirla de todas formas
                        if len(principal_solutions) < 5:
                            principal_solutions.append(sol)
                
                if principal_solutions:
                    recorder.add_step(
                        "📐 Soluciones encontradas",
                        f"Se encontraron {len(principal_solutions)} solución(es) principal(es)",
                        "Las funciones trigonométricas son periódicas, por lo que tienen infinitas soluciones.\n"
                        "Mostramos solo las soluciones principales en el intervalo [-20, 20]"
                    )
                    
                    # Mostrar cada solución
                    for i, sol in enumerate(principal_solutions[:5], 1):
                        recorder.add_step(
                            f"🎯 Solución {i}",
                            f"{var} = {sol}",
                            "Solución exacta (puede incluir π)"
                        )
                        
                        try:
                            decimal = float(sol.evalf(6))
                            radianes = decimal
                            grados = radianes * 180 / 3.14159265359
                            
                            recorder.add_step(
                                f"🔢 Conversiones {i}",
                                f"{var} ≈ {radianes:.6f} radianes\n"
                                f"{var} ≈ {grados:.2f}°",
                                "Valor en radianes y grados"
                            )
                            
                            # Verificar si es ángulo notable
                            notable_angles = {
                                0: "0°",
                                0.5236: "30° (π/6)",
                                0.7854: "45° (π/4)",
                                1.0472: "60° (π/3)",
                                1.5708: "90° (π/2)",
                                3.1416: "180° (π)",
                                4.7124: "270° (3π/2)",
                                6.2832: "360° (2π)"
                            }
                            
                            for rad, name in notable_angles.items():
                                if abs(radianes - rad) < 0.01:
                                    recorder.add_step(
                                        f"✨ Ángulo notable {i}",
                                        name,
                                        "Esta es una solución especial"
                                    )
                                    break
                        except:
                            pass
                    
                    # Explicar periodicidad
                    if trig_type in ["sin", "cos"]:
                        periodo = "2π"
                    elif trig_type == "tan":
                        periodo = "π"
                    else:
                        periodo = "depende de la función"
                    
                    if trig_type:
                        recorder.add_step(
                            "🔄 Fórmula general",
                            f"Otras soluciones: {var} = solución ± n·{periodo} (n = 1,2,3,...)",
                            f"Para {trig_func}, el período es {periodo}.\n"
                            f"Puedes obtener infinitas soluciones sumando o restando múltiplos del período"
                        )
                else:
                    recorder.add_step(
                        "⚠️ Soluciones complejas o fuera de rango",
                        "Las soluciones están fuera del rango mostrado",
                        "Prueba graficar la ecuación para visualizar las soluciones"
                    )
        
        except Exception as e:
            recorder.add_step(
                "❌ Error en la resolución",
                str(e),
                "No se pudo resolver algebraicamente. Esto es común en ecuaciones trigonométricas complejas.\n"
                "Recomendación: Usar métodos numéricos o graficar la función"
            )
            principal_solutions = []
        
        # Generar gráfica
        try:
            graph_file = self.plotter.plot_equation(left_expr, right_expr, principal_solutions, var, 'trigonometric')
        except:
            graph_file = None
            recorder.add_step(
                "⚠️ Gráfica",
                "No se pudo generar la gráfica",
                "La ecuación es demasiado compleja para graficar automáticamente"
            )
        
        return {
            'solutions': principal_solutions,
            'steps': recorder.get_steps(),
            'variable': var,
            'graph': graph_file
        }
