"""Tests unitarios para EquationClassifier"""
import pytest
import sympy as sp
from parser.equation_classifier import EquationClassifier


@pytest.mark.unit
class TestEquationClassifier:
    """Suite de tests para EquationClassifier"""

    def test_classify_linear(self, equation_classifier):
        """Test: x + 5 = 0 es lineal"""
        x = sp.Symbol('x')
        eq_type = equation_classifier.classify(x + 5, sp.Integer(0), {x})

        assert eq_type == 'linear'

    def test_classify_quadratic(self, equation_classifier):
        """Test: x^2 - 4 = 0 es cuadrática"""
        x = sp.Symbol('x')
        eq_type = equation_classifier.classify(x**2 - 4, sp.Integer(0), {x})

        assert eq_type == 'quadratic'

    def test_classify_cubic(self, equation_classifier):
        """Test: x^3 - 1 = 0 es cúbica"""
        x = sp.Symbol('x')
        eq_type = equation_classifier.classify(x**3 - 1, sp.Integer(0), {x})

        assert eq_type == 'cubic'

    def test_classify_polynomial(self, equation_classifier):
        """Test: x^4 + x^2 + 1 = 0 es polinomial"""
        x = sp.Symbol('x')
        eq_type = equation_classifier.classify(x**4 + x**2 + 1, sp.Integer(0), {x})

        assert eq_type == 'polynomial'

    def test_classify_exponential(self, equation_classifier):
        """Test: 2^x = 8 es exponencial"""
        x = sp.Symbol('x')
        eq_type = equation_classifier.classify(2**x, sp.Integer(8), {x})

        assert eq_type == 'exponential'

    def test_classify_logarithmic(self, equation_classifier):
        """Test: log(x) = 2 es logarítmica"""
        x = sp.Symbol('x')
        eq_type = equation_classifier.classify(sp.log(x), sp.Integer(2), {x})

        assert eq_type == 'logarithmic'

    def test_classify_trigonometric(self, equation_classifier):
        """Test: sin(x) = 0 es trigonométrica"""
        x = sp.Symbol('x')
        eq_type = equation_classifier.classify(sp.sin(x), sp.Integer(0), {x})

        assert eq_type == 'trigonometric'

    def test_classify_rational(self, equation_classifier):
        """Test: (x+1)/(x-1) = 2 es racional"""
        x = sp.Symbol('x')
        eq_type = equation_classifier.classify((x+1)/(x-1), sp.Integer(2), {x})

        assert eq_type in ['rational', 'linear']  # Puede simplificarse a lineal

    def test_classify_nonlinear(self, equation_classifier):
        """Test: ecuación no lineal compleja"""
        x = sp.Symbol('x')
        # Una ecuación que mezcla varios tipos
        eq_type = equation_classifier.classify(sp.sin(x) + x**2, sp.Integer(1), {x})

        assert eq_type in ['nonlinear', 'trigonometric']
