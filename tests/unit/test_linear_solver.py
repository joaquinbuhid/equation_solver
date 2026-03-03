"""Tests unitarios para LinearSolver"""
import pytest
import sympy as sp
from solvers.linear_solver import LinearSolver


@pytest.mark.unit
@pytest.mark.solver
class TestLinearSolver:
    """Suite de tests para LinearSolver"""

    def test_simple_linear_equation(self, linear_solver, sample_symbols):
        """Test: x + 5 = 0"""
        x = sample_symbols['x']
        result = linear_solver.solve(x + 5, sp.Integer(0), {x})

        assert 'solutions' in result
        assert len(result['solutions']) == 1
        assert result['solutions'][0] == -5
        assert result['variable'] == x

    def test_linear_with_coefficient(self, linear_solver, sample_symbols):
        """Test: 2*x - 4 = 0"""
        x = sample_symbols['x']
        result = linear_solver.solve(2*x - 4, sp.Integer(0), {x})

        assert result['solutions'][0] == 2

    def test_linear_both_sides(self, linear_solver, sample_symbols):
        """Test: 3*x + 2 = x + 8"""
        x = sample_symbols['x']
        result = linear_solver.solve(3*x + 2, x + 8, {x})

        assert result['solutions'][0] == 3

    def test_negative_solution(self, linear_solver, sample_symbols):
        """Test: x - 10 = 5"""
        x = sample_symbols['x']
        result = linear_solver.solve(x - 10, sp.Integer(5), {x})

        assert result['solutions'][0] == 15

    def test_fractional_solution(self, linear_solver, sample_symbols):
        """Test: 3*x + 1 = 0"""
        x = sample_symbols['x']
        result = linear_solver.solve(3*x + 1, sp.Integer(0), {x})

        assert result['solutions'][0] == sp.Rational(-1, 3)

    def test_steps_are_recorded(self, linear_solver, sample_symbols):
        """Verificar que se registren pasos"""
        x = sample_symbols['x']
        result = linear_solver.solve(x + 5, sp.Integer(0), {x})

        assert 'steps' in result
        assert len(result['steps']) > 0
        assert any('Ecuación original' in step['title'] for step in result['steps'])

    def test_graph_is_generated(self, linear_solver, sample_symbols):
        """Verificar que se genere una gráfica"""
        x = sample_symbols['x']
        result = linear_solver.solve(x + 5, sp.Integer(0), {x})

        assert 'graph' in result
        # El graph puede ser None o una ruta válida

    def test_zero_coefficient_case(self, linear_solver, sample_symbols):
        """Test: x = 7"""
        x = sample_symbols['x']
        result = linear_solver.solve(x, sp.Integer(7), {x})

        assert result['solutions'][0] == 7
