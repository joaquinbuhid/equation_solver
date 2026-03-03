"""Clase abstracta base para todos los solvers"""
from abc import ABC, abstractmethod
from typing import Dict, Any, Set
import sympy as sp


class EquationSolver(ABC):
    """
    Clase base abstracta para todos los solucionadores de ecuaciones.

    Todos los solvers deben heredar de esta clase e implementar el método solve.
    """

    @abstractmethod
    def solve(self, left_expr: sp.Expr, right_expr: sp.Expr, variables: Set[sp.Symbol]) -> Dict[str, Any]:
        """
        Resuelve una ecuación y devuelve los resultados con pasos detallados.

        Args:
            left_expr: Expresión del lado izquierdo de la ecuación
            right_expr: Expresión del lado derecho de la ecuación
            variables: Conjunto de variables simbólicas en la ecuación

        Returns:
            Diccionario con:
                - 'solutions': Lista de soluciones
                - 'steps': Lista de pasos explicativos
                - 'variable': Variable principal resuelta
                - 'graph': Ruta al archivo de gráfica (opcional)

        Raises:
            ValueError: Si la ecuación no es válida para este solver
            TypeError: Si los tipos de los argumentos no son correctos
        """
        pass

    def __repr__(self) -> str:
        """Representación string del solver"""
        return f"<{self.__class__.__name__}>"
