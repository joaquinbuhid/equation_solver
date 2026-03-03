"""Analizador de funciones CORREGIDO sin errores de StepRecorder"""
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
from utils.plot_helper import get_plot_path, sanitize_filename, open_plot_in_browser

class FunctionAnalyzer:
    """Analiza cualquier tipo de función matemática - VERSIÓN CORREGIDA"""
    
    def __init__(self):
        self.function_types = {
            'linear': 'Función Lineal',
            'quadratic': 'Función Cuadrática', 
            'cubic': 'Función Cúbica',
            'polynomial': 'Función Polinomial',
            'trigonometric': 'Función Trigonométrica',
            'exponential': 'Función Exponencial',
            'logarithmic': 'Función Logarítmica',
            'rational': 'Función Racional',
            'custom': 'Función Personalizada'
        }
    
    def analyze_function(self, function_expr, func_type=None):
        """Analiza cualquier función completamente - MÉTODO CORREGIDO"""
        # Usar lista simple en lugar de StepRecorder para evitar errores
        steps = []
        
        x = sp.Symbol('x')
        
        # Parsear función
        try:
            if isinstance(function_expr, str):
                func = sp.sympify(function_expr.replace('^', '**'))
            else:
                func = function_expr
        except:
            raise ValueError("No se pudo interpretar la función")
        
        # Detectar tipo automáticamente si no se especifica
        if func_type is None:
            func_type = self._detect_function_type(func)
        
        steps.append({
            'title': 'Función a analizar',
            'content': f"f(x) = {func}",
            'explanation': f"Tipo: {self.function_types.get(func_type, 'Función General')}"
        })
        
        # Análisis básico
        analysis = self._basic_analysis(func, steps)
        
        # Análisis específico por tipo
        if func_type == 'quadratic':
            analysis.update(self._analyze_quadratic(func, steps))
        elif func_type == 'linear':
            analysis.update(self._analyze_linear(func, steps))
        elif func_type == 'cubic':
            analysis.update(self._analyze_cubic(func, steps))
        elif func_type == 'trigonometric':
            analysis.update(self._analyze_trigonometric(func, steps))
        elif func_type == 'exponential':
            analysis.update(self._analyze_exponential(func, steps))
        elif func_type == 'logarithmic':
            analysis.update(self._analyze_logarithmic(func, steps))
        elif func_type == 'rational':
            analysis.update(self._analyze_rational(func, steps))
        
        # Generar gráfica
        graph_filename = self._generate_graph(func, func_type)
        
        return {
            'function': func,
            'type': func_type,
            'analysis': analysis,
            'steps': steps,
            'graph': graph_filename
        }
    
    def _detect_function_type(self, func):
        """Detecta automáticamente el tipo de función"""
        x = sp.Symbol('x')
        
        # Verificar si es polinomial
        try:
            if func.is_polynomial(x):
                degree = sp.degree(func, x)
                if degree == 1:
                    return 'linear'
                elif degree == 2:
                    return 'quadratic'
                elif degree == 3:
                    return 'cubic'
                else:
                    return 'polynomial'
        except:
            pass
        
        # Verificar funciones especiales
        func_str = str(func).lower()
        if any(trig in func_str for trig in ['sin', 'cos', 'tan', 'sec', 'csc', 'cot']):
            return 'trigonometric'
        elif any(exp in func_str for exp in ['exp', '**x', '^x']) and 'log' not in func_str:
            return 'exponential'
        elif any(log in func_str for log in ['log', 'ln']):
            return 'logarithmic'
        elif '/' in func_str:
            return 'rational'
        
        return 'custom'
    
    def _basic_analysis(self, func, steps):
        """Análisis básico aplicable a cualquier función"""
        x = sp.Symbol('x')
        analysis = {}
        
        # Dominio
        try:
            domain = "ℝ (todos los reales)"
            analysis['domain'] = domain
            
            steps.append({
                'title': 'Dominio',
                'content': domain,
                'explanation': "Conjunto de valores de x para los cuales la función está definida"
            })
        except:
            analysis['domain'] = "ℝ (todos los reales)"
        
        # Derivada
        try:
            derivative = sp.diff(func, x)
            analysis['derivative'] = derivative
            
            steps.append({
                'title': 'Derivada',
                'content': f"f'(x) = {derivative}",
                'explanation': "Indica la pendiente y crecimiento de la función"
            })
        except:
            analysis['derivative'] = None
        
        # Puntos críticos
        try:
            if analysis.get('derivative'):
                critical_points = sp.solve(analysis['derivative'], x)
                if critical_points:
                    real_critical = [pt for pt in critical_points if pt.is_real or pt.is_number]
                    if real_critical:
                        analysis['critical_points'] = real_critical
                        steps.append({
                            'title': 'Puntos críticos',
                            'content': f"x = {real_critical}",
                            'explanation': "Puntos donde la derivada es 0 (máximos, mínimos, inflexión)"
                        })
                    else:
                        analysis['critical_points'] = []
                else:
                    analysis['critical_points'] = []
        except:
            analysis['critical_points'] = []
        
        # Intersección con eje y
        try:
            y_intercept = func.subs(x, 0)
            analysis['y_intercept'] = y_intercept
            
            steps.append({
                'title': 'Intersección con eje y',
                'content': f"(0, {y_intercept})",
                'explanation': "Punto donde la función cruza el eje y"
            })
        except:
            analysis['y_intercept'] = None
        
        # Intersecciones con eje x (ceros)
        try:
            x_intercepts = sp.solve(func, x)
            if x_intercepts:
                real_intercepts = [pt for pt in x_intercepts if pt.is_real or pt.is_number]
                if real_intercepts:
                    analysis['x_intercepts'] = real_intercepts
                    intercept_points = [f"({pt}, 0)" for pt in real_intercepts]
                    steps.append({
                        'title': 'Intersecciones con eje x',
                        'content': f"{', '.join(intercept_points)}",
                        'explanation': "Puntos donde la función cruza el eje x (ceros de la función)"
                    })
                else:
                    analysis['x_intercepts'] = []
            else:
                analysis['x_intercepts'] = []
        except:
            analysis['x_intercepts'] = []
        
        return analysis
    
    def _analyze_quadratic(self, func, steps):
        """Análisis específico para funciones cuadráticas"""
        x = sp.Symbol('x')
        
        try:
            # Extraer coeficientes
            expanded = sp.expand(func)
            coeffs = sp.Poly(expanded, x).all_coeffs()
            
            if len(coeffs) >= 3:
                a, b, c = coeffs[0], coeffs[1], coeffs[2]
            elif len(coeffs) == 2:
                a, b, c = coeffs[0], coeffs[1], 0
            else:
                a, b, c = coeffs[0], 0, 0
            
            analysis = {}
            
            # Vértice
            vertex_x = -b / (2*a)
            vertex_y = func.subs(x, vertex_x)
            analysis['vertex'] = (vertex_x, vertex_y)
            
            steps.append({
                'title': 'Vértice',
                'content': f"({vertex_x}, {vertex_y})",
                'explanation': "Punto máximo o mínimo de la parábola"
            })
            
            # Concavidad
            if a > 0:
                concavity = "hacia arriba (∪)"
                analysis['concavity'] = "up"
            else:
                concavity = "hacia abajo (∩)"
                analysis['concavity'] = "down"
            
            steps.append({
                'title': 'Concavidad',
                'content': concavity,
                'explanation': f"Coeficiente de x²: a = {a}"
            })
            
            # Discriminante
            discriminant = b**2 - 4*a*c
            analysis['discriminant'] = discriminant
            
            if discriminant > 0:
                intercept_desc = "2 intersecciones reales"
            elif discriminant == 0:
                intercept_desc = "1 intersección (tangente)"
            else:
                intercept_desc = "No intersecciones reales"
            
            steps.append({
                'title': 'Discriminante',
                'content': f"Δ = {discriminant}",
                'explanation': intercept_desc
            })
            
            # Rango
            if a > 0:
                range_desc = f"[{vertex_y}, +∞)"
            else:
                range_desc = f"(-∞, {vertex_y}]"
            
            analysis['range'] = range_desc
            
            steps.append({
                'title': 'Rango',
                'content': range_desc,
                'explanation': "Conjunto de valores que puede tomar f(x)"
            })
            
            return analysis
            
        except Exception as e:
            return {'range': "Error en análisis cuadrático"}
    
    def _analyze_linear(self, func, steps):
        """Análisis específico para funciones lineales"""
        x = sp.Symbol('x')
        
        try:
            expanded = sp.expand(func)
            coeffs = sp.Poly(expanded, x).all_coeffs()
            
            if len(coeffs) >= 2:
                m, b = coeffs[0], coeffs[1]
            else:
                m, b = coeffs[0], 0
            
            analysis = {
                'slope': m,
                'y_intercept': b,
                'range': "ℝ (todos los reales)"
            }
            
            steps.append({
                'title': 'Pendiente',
                'content': f"m = {m}",
                'explanation': "Indica qué tan inclinada está la recta"
            })
            
            if m > 0:
                behavior = "creciente"
            elif m < 0:
                behavior = "decreciente"
            else:
                behavior = "constante"
            
            steps.append({
                'title': 'Comportamiento',
                'content': behavior,
                'explanation': f"La función es {behavior} en todo su dominio"
            })
            
            return analysis
            
        except:
            return {'range': "ℝ (todos los reales)"}
    
    def _analyze_cubic(self, func, steps):
        """Análisis específico para funciones cúbicas"""
        x = sp.Symbol('x')
        
        try:
            second_derivative = sp.diff(func, x, 2)
            
            steps.append({
                'title': 'Segunda derivada',
                'content': f"f''(x) = {second_derivative}",
                'explanation': "Indica la concavidad de la función"
            })
            
            return {'range': "ℝ (todos los reales)"}
        except:
            return {'range': "ℝ (todos los reales)"}
    
    def _analyze_trigonometric(self, func, steps):
        """Análisis específico para funciones trigonométricas"""
        
        steps.append({
            'title': 'Periodicidad',
            'content': "Función periódica",
            'explanation': "Se repite en intervalos regulares"
        })
        
        return {'range': "Depende de la función específica"}
    
    def _analyze_exponential(self, func, steps):
        """Análisis específico para funciones exponenciales"""
        
        steps.append({
            'title': 'Crecimiento',
            'content': "Crecimiento exponencial",
            'explanation': "Crece muy rápidamente"
        })
        
        return {'range': "(0, +∞)"}
    
    def _analyze_logarithmic(self, func, steps):
        """Análisis específico para funciones logarítmicas"""
        
        steps.append({
            'title': 'Dominio especial',
            'content': "x > 0",
            'explanation': "Los logaritmos solo están definidos para números positivos"
        })
        
        return {'range': "ℝ (todos los reales)"}
    
    def _analyze_rational(self, func, steps):
        """Análisis específico para funciones racionales"""
        
        steps.append({
            'title': 'Asíntotas',
            'content': "Posibles asíntotas verticales y horizontales",
            'explanation': "Líneas que la función se acerca pero nunca toca"
        })
        
        return {'range': "Depende de la función específica"}
    
    def _generate_graph(self, func, func_type):
        """Genera gráfica de la función"""
        try:
            x = sp.Symbol('x')
            
            # Determinar rango de x según el tipo
            if func_type == 'logarithmic':
                x_range = (0.1, 10)
            elif func_type == 'trigonometric':
                x_range = (-2*np.pi, 2*np.pi)
            else:
                x_range = (-10, 10)
            
            # Crear función lambda
            f_lambdified = sp.lambdify(x, func, modules=['numpy'])
            
            # Generar puntos
            x_vals = np.linspace(x_range[0], x_range[1], 1000)
            
            # Calcular y_vals manejando errores
            y_vals = []
            for x_val in x_vals:
                try:
                    y_val = f_lambdified(x_val)
                    if np.isfinite(y_val):
                        y_vals.append(y_val)
                    else:
                        y_vals.append(np.nan)
                except:
                    y_vals.append(np.nan)
            
            y_vals = np.array(y_vals)
            
            # Crear gráfica
            plt.figure(figsize=(12, 8))
            plt.plot(x_vals, y_vals, 'b-', linewidth=2, label=f'f(x) = {func}')
            
            # Líneas de referencia
            plt.axhline(y=0, color='k', linewidth=0.5, alpha=0.7)
            plt.axvline(x=0, color='k', linewidth=0.5, alpha=0.7)
            
            # Grid
            plt.grid(True, alpha=0.3)
            
            # Etiquetas y título
            plt.xlabel('x', fontsize=12, fontweight='bold')
            plt.ylabel('f(x)', fontsize=12, fontweight='bold')
            plt.title(f'Gráfica de f(x) = {func}', fontsize=14, fontweight='bold')
            plt.legend(fontsize=11)
            
            # Ajustar límites del eje y
            valid_y = y_vals[np.isfinite(y_vals)]
            if len(valid_y) > 0:
                y_margin = 0.1 * (np.max(valid_y) - np.min(valid_y))
                if y_margin > 0:
                    plt.ylim(np.min(valid_y) - y_margin, np.max(valid_y) + y_margin)
            
            plt.tight_layout()

            # Guardar archivo con nombre descriptivo
            func_str_clean = sanitize_filename(str(func))
            filename = get_plot_path(f'funcion_{func_str_clean}_analisis.png')
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            plt.close()

            # Abrir en navegador
            open_plot_in_browser(filename)

            return filename
            
        except Exception as e:
            print(f"Error generando gráfica: {e}")
            return None
