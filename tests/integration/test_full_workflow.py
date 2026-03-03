"""Tests de integración para flujo completo"""
import pytest
from parser.input_parser import InputParser
from parser.equation_classifier import EquationClassifier
from solvers.linear_solver import LinearSolver
from solvers.quadratic_solver import QuadraticSolver
from solvers.cubic_solver import CubicSolver


@pytest.mark.integration
class TestFullWorkflow:
    """Tests de integración para el flujo completo: parse -> classify -> solve"""

    def test_linear_workflow(self):
        """Flujo completo: ecuación lineal"""
        # 1. Parse
        parser = InputParser()
        parsed = parser.parse("2*x + 6 = 0")
        assert parsed is not None

        # 2. Classify
        classifier = EquationClassifier()
        eq_type = classifier.classify(
            parsed['left_expr'],
            parsed['right_expr'],
            parsed['variables']
        )
        assert eq_type == 'linear'

        # 3. Solve
        solver = LinearSolver()
        result = solver.solve(
            parsed['left_expr'],
            parsed['right_expr'],
            parsed['variables']
        )

        assert result['solutions'][0] == -3
        assert len(result['steps']) > 0

    def test_quadratic_workflow(self):
        """Flujo completo: ecuación cuadrática"""
        # Parse: x^2 - 5*x + 6 = 0
        parser = InputParser()
        parsed = parser.parse("x^2 - 5*x + 6 = 0")

        # Classify
        classifier = EquationClassifier()
        eq_type = classifier.classify(
            parsed['left_expr'],
            parsed['right_expr'],
            parsed['variables']
        )
        assert eq_type == 'quadratic'

        # Solve
        solver = QuadraticSolver()
        result = solver.solve(
            parsed['left_expr'],
            parsed['right_expr'],
            parsed['variables']
        )

        solutions = result['solutions']
        assert 2 in solutions
        assert 3 in solutions
        assert 'steps' in result
        assert result['variable'] is not None

    def test_auto_add_zero(self):
        """Test: parser agrega = 0 automáticamente"""
        parser = InputParser()
        parsed = parser.parse("x^2 - 4")

        classifier = EquationClassifier()
        eq_type = classifier.classify(
            parsed['left_expr'],
            parsed['right_expr'],
            parsed['variables']
        )
        assert eq_type == 'quadratic'

        solver = QuadraticSolver()
        result = solver.solve(
            parsed['left_expr'],
            parsed['right_expr'],
            parsed['variables']
        )

        assert -2 in result['solutions']
        assert 2 in result['solutions']

    def test_cubic_workflow(self):
        """Flujo completo: ecuación cúbica"""
        parser = InputParser()
        parsed = parser.parse("x^3 - 1 = 0")

        classifier = EquationClassifier()
        eq_type = classifier.classify(
            parsed['left_expr'],
            parsed['right_expr'],
            parsed['variables']
        )
        assert eq_type == 'cubic'

        solver = CubicSolver()
        result = solver.solve(
            parsed['left_expr'],
            parsed['right_expr'],
            parsed['variables']
        )

        # x^3 = 1 tiene 3 soluciones (1 real, 2 complejas)
        assert len(result['solutions']) in [1, 3]
        assert 1 in result['solutions']

    def test_fractional_result(self):
        """Test: resultado fraccionario"""
        parser = InputParser()
        parsed = parser.parse("3*x + 1 = 0")

        solver = LinearSolver()
        result = solver.solve(
            parsed['left_expr'],
            parsed['right_expr'],
            parsed['variables']
        )

        # Solución: x = -1/3
        import sympy as sp
        assert result['solutions'][0] == sp.Rational(-1, 3)

    @pytest.mark.slow
    def test_multiple_equations(self):
        """Test: resolver múltiples ecuaciones en secuencia"""
        equations = [
            "x + 5 = 0",
            "x^2 - 4 = 0",
            "2*x - 10 = 0"
        ]

        parser = InputParser()
        classifier = EquationClassifier()

        for eq in equations:
            parsed = parser.parse(eq)
            assert parsed is not None

            eq_type = classifier.classify(
                parsed['left_expr'],
                parsed['right_expr'],
                parsed['variables']
            )
            assert eq_type in ['linear', 'quadratic', 'cubic', 'polynomial']
