"""StepRecorder universal compatible con ecuaciones Y funciones"""

class StepRecorder:
    """Grabador de pasos universal compatible con todos los módulos"""
    
    def __init__(self):
        self.steps = []
    
    def add_step(self, title, content="", explanation="", description=""):
        """Agrega un paso compatible con ambos formatos"""
        # Si description está vacío pero explanation no, usar explanation como description
        if not description and explanation:
            description = explanation
        
        # Si explanation está vacío pero description no, usar description como explanation
        if not explanation and description:
            explanation = description
        
        step = {
            'title': title,
            'content': content,
            'explanation': explanation,
            'description': description if description else explanation,
            'equation': content,  # Para compatibilidad con ecuaciones
            'result': content     # Para compatibilidad adicional
        }
        self.steps.append(step)
    
    def add_equation_step(self, title, equation, description=""):
        """Método específico para ecuaciones (mantiene compatibilidad)"""
        self.add_step(title, equation, description, description)
    
    def add_calculation_step(self, operation, result, explanation=""):
        """Método específico para cálculos"""
        self.add_step(operation, result, explanation, explanation)
    
    def get_steps(self):
        """Retorna todos los pasos grabados"""
        return self.steps
    
    def clear(self):
        """Limpia todos los pasos"""
        self.steps = []
    
    # Métodos adicionales para compatibilidad total
    def record_step(self, title, content, description=""):
        """Método alternativo usado por algunos solvers"""
        self.add_step(title, content, description, description)
    
    def add_result_step(self, title, equation, description=""):
        """Método para resultados"""
        self.add_step(title, equation, description, description)
