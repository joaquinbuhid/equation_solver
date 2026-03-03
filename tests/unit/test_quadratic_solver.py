"""Tests unitarios para QuadraticSolver"""
import pytest
import sympy as sp
from solvers.quadratic_solver import QuadraticSolver


@pytest.mark.unit
@pytest.mark.solver
class TestQuadraticSolver:
    """Suite de tests para QuadraticSolver"""

    def test_simple_quadratic(self, quadratic_solver, sample_symbols):
        """Test: x^2 - 4 = 0"""
        x = sample_symbols['x']
        result = quadratic_solver.solve(x**2 - 4, sp.Integer(0), {x})

        assert 'solutions' in result
        assert len(result['solutions']) == 2
        assert -2 in result['solutions']
        assert 2 in result['solutions']

    def test_standard_form(self, quadratic_solver, sample_symbols):
        """Test: x^2 - 5*x + 6 = 0 (soluciones: 2, 3)"""
        x = sample_symbols['x']
        result = quadratic_solver.solve(x**2 - 5*x + 6, sp.Integer(0), {x})

        solutions = result['solutions']
        assert len(solutions) == 2
        assert 2 in solutions
        assert 3 in solutions

    def test_double_root(self, quadratic_solver, sample_symbols):
        """Test: (x-3)^2 = 0 (raíz doble en x=3)"""
        x = sample_symbols['x']
        expr = sp.expand((x-3)**2)
        result = quadratic_solver.solve(expr, sp.Integer(0), {x})

        # Raíz doble
        assert len(result['solutions']) in [1, 2]  # Sympy puede devolver 1 o 2 soluciones iguales
        assert 3 in result['solutions']

    def test_no_real_roots(self, quadratic_solver, sample_symbols):
        """Test: x^2 + 1 = 0 (soluciones complejas)"""
        x = sample_symbols['x']
        result = quadratic_solver.solve(x**2 + 1, sp.Integer(0), {x})

        solutions = result['solutions']
        assert len(solutions) == 2
        # Verificar que son complejas
        assert any(sol.is_imaginary or sol.has(sp.I) for sol in solutions)

    def test_leading_coefficient(self, quadratic_solver, sample_symbols):
        """Test: 2*x^2 - 8 = 0"""
        x = sample_symbols['x']
        result = quadratic_solver.solve(2*x**2 - 8, sp.Integer(0), {x})

        solutions = result['solutions']
        assert -2 in solutions
        assert 2 in solutions

    def test_both_sides_equation(self, quadratic_solver, sample_symbols):
        """Test: x^2 + x = 2"""
        x = sample_symbols['x']
        result = quadratic_solver.solve(x**2 + x, sp.Integer(2), {x})

        assert len(result['solutions']) == 2

    def test_steps_recorded(self, quadratic_solver, sample_symbols):
        """Verificar pasos incluyen discriminante"""
        x = sample_symbols['x']
        result = quadratic_solver.solve(x**2 - 4, sp.Integer(0), {x})

        assert 'steps' in result
        assert len(result['steps']) > 0
        # Debe mencionar discriminante
        step_titles = [step['title'] for step in result['steps']]
        assert any('discriminante' in title.lower() or 'Δ' in title for title in step_titles)

    def test_negative_discriminant_steps(self, quadratic_solver, sample_symbols):
        """Verificar que se explique el caso de soluciones complejas"""
        x = sample_symbols['x']
        result = quadratic_solver.solve(x**2 + 1, sp.Integer(0), {x})

        step_contents = ' '.join([step['content'] + step['explanation'] for step in result['steps']])
        assert 'complejas' in step_contents.lower() or 'imaginaria' in step_contents.lower()

    def test_fractional_coefficients(self, quadratic_solver, sample_symbols):
        """Test: x^2 - (1/2)*x - 1 = 0"""
        x = sample_symbols['x']
        result = quadratic_solver.solve(x**2 - sp.Rational(1,2)*x - 1, sp.Integer(0), {x})

        assert len(result['solutions']) == 2
        assert all(isinstance(sol, (sp.Rational, sp.Float, sp.Number, sp.Integer)) or sol.is_real for sol in result['solutions'])
