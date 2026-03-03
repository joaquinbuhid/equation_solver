"""Analizador de múltiples funciones simultáneamente"""
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
from utils.plot_helper import get_plot_path, sanitize_filename, open_plot_in_browser

class MultipleFunctionsAnalyzer:
    """Analiza múltiples funciones de forma comparativa"""
    
    def analyze_two_functions(self, func1_str, func2_str, vars_list=['x'], x_range=(-10, 10)):
        """Analiza dos funciones comparativamente"""
        steps = []
        
        x = sp.Symbol(vars_list[0])
        
        steps.append({
            'title': 'Funciones a analizar',
            'content': f"f₁(x) = {func1_str}\nf₂(x) = {func2_str}",
            'explanation': "Análisis comparativo de dos funciones"
        })
        
        try:
            # Parsear funciones
            func1 = sp.sympify(func1_str.replace('^', '**'))
            func2 = sp.sympify(func2_str.replace('^', '**'))
            
            # Análisis individual
            analysis1 = self._analyze_single_function(func1, 'f₁', steps)
            analysis2 = self._analyze_single_function(func2, 'f₂', steps)
            
            # Análisis comparativo
            self._comparative_analysis(func1, func2, analysis1, analysis2, steps)
            
            # Intersecciones
            intersections = self._find_intersections(func1, func2, x, steps)
            
            # Generar gráfica comparativa
            graph_filename = self._plot_two_functions(func1, func2, func1_str, func2_str, x_range, intersections)
            
            return {
                'steps': steps,
                'function1': func1,
                'function2': func2,
                'analysis1': analysis1,
                'analysis2': analysis2,
                'intersections': intersections,
                'graph': graph_filename
            }
            
        except Exception as e:
            return {
                'steps': steps,
                'error': f"Error en análisis: {str(e)}"
            }
    
    def analyze_three_functions(self, func1_str, func2_str, func3_str, vars_list=['x'], x_range=(-10, 10)):
        """Analiza tres funciones simultáneamente"""
        steps = []
        
        x = sp.Symbol(vars_list[0])
        
        steps.append({
            'title': 'Tres funciones a analizar',
            'content': f"f₁(x) = {func1_str}\nf₂(x) = {func2_str}\nf₃(x) = {func3_str}",
            'explanation': "Análisis comparativo de tres funciones"
        })
        
        try:
            # Parsear funciones
            func1 = sp.sympify(func1_str.replace('^', '**'))
            func2 = sp.sympify(func2_str.replace('^', '**'))
            func3 = sp.sympify(func3_str.replace('^', '**'))
            
            # Análisis individual
            analysis1 = self._analyze_single_function(func1, 'f₁', steps)
            analysis2 = self._analyze_single_function(func2, 'f₂', steps)
            analysis3 = self._analyze_single_function(func3, 'f₃', steps)
            
            # Intersecciones entre pares
            int_12 = self._find_intersections(func1, func2, x, steps, "f₁ y f₂")
            int_13 = self._find_intersections(func1, func3, x, steps, "f₁ y f₃")
            int_23 = self._find_intersections(func2, func3, x, steps, "f₂ y f₃")
            
            # Generar gráfica
            graph_filename = self._plot_three_functions(func1, func2, func3, func1_str, func2_str, func3_str, x_range)
            
            return {
                'steps': steps,
                'functions': [func1, func2, func3],
                'analyses': [analysis1, analysis2, analysis3],
                'intersections': {
                    'f1_f2': int_12,
                    'f1_f3': int_13,
                    'f2_f3': int_23
                },
                'graph': graph_filename
            }
            
        except Exception as e:
            return {
                'steps': steps,
                'error': f"Error en análisis: {str(e)}"
            }
    
    def _analyze_single_function(self, func, name, steps):
        """Análisis básico de una función individual"""
        x = sp.Symbol('x')
        
        analysis = {}
        
        try:
            # Derivada
            derivative = sp.diff(func, x)
            analysis['derivative'] = derivative
            
            # Puntos críticos
            critical_points = sp.solve(derivative, x)
            real_critical = [pt for pt in critical_points if pt.is_real]
            analysis['critical_points'] = real_critical
            
            # Ceros
            zeros = sp.solve(func, x)
            real_zeros = [pt for pt in zeros if pt.is_real]
            analysis['zeros'] = real_zeros
            
            steps.append({
                'title': f'Análisis de {name}',
                'content': f"Derivada: {name}'(x) = {derivative}\nPuntos críticos: {real_critical}\nCeros: {real_zeros}",
                'explanation': f"Propiedades básicas de {name}(x)"
            })
            
        except:
            analysis = {'error': 'No se pudo analizar'}
        
        return analysis
    
    def _comparative_analysis(self, func1, func2, analysis1, analysis2, steps):
        """Análisis comparativo entre funciones"""
        
        comparisons = []
        
        # Comparar número de puntos críticos
        if 'critical_points' in analysis1 and 'critical_points' in analysis2:
            cp1 = len(analysis1['critical_points'])
            cp2 = len(analysis2['critical_points'])
            comparisons.append(f"Puntos críticos: f₁ tiene {cp1}, f₂ tiene {cp2}")
        
        # Comparar número de ceros
        if 'zeros' in analysis1 and 'zeros' in analysis2:
            z1 = len(analysis1['zeros'])
            z2 = len(analysis2['zeros'])
            comparisons.append(f"Ceros: f₁ tiene {z1}, f₂ tiene {z2}")
        
        if comparisons:
            steps.append({
                'title': 'Análisis comparativo',
                'content': '\n'.join(comparisons),
                'explanation': "Comparación de propiedades entre las funciones"
            })
    
    def _find_intersections(self, func1, func2, x, steps, label=""):
        """Encuentra intersecciones entre dos funciones"""
        try:
            # Resolver f1(x) = f2(x)
            equation = Eq(func1, func2)
            intersections = solve(equation, x)
            
            real_intersections = []
            for intersection in intersections:
                if intersection.is_real:
                    y_val = func1.subs(x, intersection)
                    real_intersections.append((intersection, y_val))
            
            if real_intersections:
                content = []
                for i, (x_val, y_val) in enumerate(real_intersections, 1):
                    content.append(f"Punto {i}: ({x_val}, {y_val})")
                
                steps.append({
                    'title': f'Intersecciones {label}',
                    'content': '\n'.join(content),
                    'explanation': f"Puntos donde las funciones {label} se cruzan"
                })
            
            return real_intersections
            
        except:
            return []
    
    def _plot_two_functions(self, func1, func2, func1_str, func2_str, x_range, intersections):
        """Grafica dos funciones con sus intersecciones"""
        try:
            x = sp.Symbol('x')
            
            # Crear función lambda
            f1_lambdified = sp.lambdify(x, func1, modules=['numpy'])
            f2_lambdified = sp.lambdify(x, func2, modules=['numpy'])
            
            # Generar puntos
            x_vals = np.linspace(x_range[0], x_range[1], 1000)
            y1_vals = [f1_lambdified(x_val) for x_val in x_vals]
            y2_vals = [f2_lambdified(x_val) for x_val in x_vals]
            
            # Crear gráfica
            plt.figure(figsize=(12, 8))
            plt.plot(x_vals, y1_vals, 'b-', linewidth=2, label=f'f₁(x) = {func1_str}')
            plt.plot(x_vals, y2_vals, 'r-', linewidth=2, label=f'f₂(x) = {func2_str}')
            
            # Marcar intersecciones
            if intersections:
                for x_int, y_int in intersections:
                    plt.plot(float(x_int), float(y_int), 'go', markersize=8, label=f'Intersección')
            
            # Configurar gráfica
            plt.axhline(y=0, color='k', linewidth=0.5, alpha=0.7)
            plt.axvline(x=0, color='k', linewidth=0.5, alpha=0.7)
            plt.grid(True, alpha=0.3)
            plt.xlabel('x', fontsize=12, fontweight='bold')
            plt.ylabel('f(x)', fontsize=12, fontweight='bold')
            plt.title('Análisis Comparativo de Dos Funciones', fontsize=14, fontweight='bold')
            plt.legend()
            plt.tight_layout()

            # Guardar archivo con nombre descriptivo
            func1_name = sanitize_filename(func1_str)
            func2_name = sanitize_filename(func2_str)
            filename = get_plot_path(f'dos_funciones_{func1_name}_y_{func2_name}.png')
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            plt.close()

            # Abrir en navegador
            open_plot_in_browser(filename)

            return filename
            
        except Exception as e:
            print(f"Error generando gráfica: {e}")
            return None
    
    def _plot_three_functions(self, func1, func2, func3, func1_str, func2_str, func3_str, x_range):
        """Grafica tres funciones"""
        try:
            x = sp.Symbol('x')
            
            # Crear funciones lambda
            f1_lambdified = sp.lambdify(x, func1, modules=['numpy'])
            f2_lambdified = sp.lambdify(x, func2, modules=['numpy'])
            f3_lambdified = sp.lambdify(x, func3, modules=['numpy'])
            
            # Generar puntos
            x_vals = np.linspace(x_range[0], x_range[1], 1000)
            y1_vals = [f1_lambdified(x_val) for x_val in x_vals]
            y2_vals = [f2_lambdified(x_val) for x_val in x_vals]
            y3_vals = [f3_lambdified(x_val) for x_val in x_vals]
            
            # Crear gráfica
            plt.figure(figsize=(12, 8))
            plt.plot(x_vals, y1_vals, 'b-', linewidth=2, label=f'f₁(x) = {func1_str}')
            plt.plot(x_vals, y2_vals, 'r-', linewidth=2, label=f'f₂(x) = {func2_str}')
            plt.plot(x_vals, y3_vals, 'g-', linewidth=2, label=f'f₃(x) = {func3_str}')
            
            # Configurar gráfica
            plt.axhline(y=0, color='k', linewidth=0.5, alpha=0.7)
            plt.axvline(x=0, color='k', linewidth=0.5, alpha=0.7)
            plt.grid(True, alpha=0.3)
            plt.xlabel('x', fontsize=12, fontweight='bold')
            plt.ylabel('f(x)', fontsize=12, fontweight='bold')
            plt.title('Análisis Comparativo de Tres Funciones', fontsize=14, fontweight='bold')
            plt.legend()
            plt.tight_layout()

            # Guardar archivo con nombre descriptivo
            func1_name = sanitize_filename(func1_str)
            func2_name = sanitize_filename(func2_str)
            func3_name = sanitize_filename(func3_str)
            filename = get_plot_path(f'tres_funciones_{func1_name}_{func2_name}_{func3_name}.png')
            plt.savefig(filename, dpi=150, bbox_inches='tight')
            plt.close()

            # Abrir en navegador
            open_plot_in_browser(filename)

            return filename
            
        except Exception as e:
            print(f"Error generando gráfica: {e}")
            return None
