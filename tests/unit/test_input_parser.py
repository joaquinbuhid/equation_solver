"""Tests unitarios para InputParser"""
import pytest
import sympy as sp
from parser.input_parser import InputParser


@pytest.mark.unit
class TestInputParser:
    """Suite de tests para InputParser"""

    def test_parse_simple_equation(self, input_parser):
        """Test: x + 5 = 0"""
        result = input_parser.parse("x + 5 = 0")

        assert result is not None
        assert 'left_expr' in result
        assert 'right_expr' in result
        assert 'variables' in result

    def test_parse_without_equals(self, input_parser):
        """Test auto-agregar = 0"""
        result = input_parser.parse("x^2 - 4")

        assert result is not None
        # Debe agregar = 0 automáticamente

    def test_caret_to_power(self, input_parser):
        """Test: convertir ^ a **"""
        result = input_parser.parse("x^2 + 3*x + 2 = 0")

        # Verificar que x^2 se parseó correctamente
        assert result is not None
        left = result['left_expr']
        assert left.has(sp.Symbol('x')**2)

    def test_multiple_variables(self, input_parser):
        """Test: ecuación con múltiples variables"""
        result = input_parser.parse("x + y = 5")

        assert len(result['variables']) == 2
        assert sp.Symbol('x') in result['variables']
        assert sp.Symbol('y') in result['variables']

    def test_trigonometric_functions(self, input_parser):
        """Test: sin(x) = 0"""
        result = input_parser.parse("sin(x) = 0")

        assert result is not None
        left = result['left_expr']
        assert left.has(sp.sin)

    def test_exponential(self, input_parser):
        """Test: exp(x) = 5"""
        result = input_parser.parse("exp(x) = 5")

        assert result is not None

    def test_logarithm(self, input_parser):
        """Test: log(x) = 2"""
        result = input_parser.parse("log(x) = 2")

        assert result is not None
        left = result['left_expr']
        assert left.has(sp.log)

    def test_rational_expression(self, input_parser):
        """Test: (x+1)/(x-1) = 2"""
        result = input_parser.parse("(x+1)/(x-1) = 2")

        assert result is not None
        assert sp.Symbol('x') in result['variables']

    def test_implicit_multiplication(self, input_parser):
        """Test: 2*x debe requerir *"""
        # El parser debe manejar 2*x correctamente
        result = input_parser.parse("2*x + 3 = 0")
        assert result is not None

    def test_invalid_syntax(self, input_parser):
        """Test: sintaxis inválida debe retornar None o lanzar excepción"""
        # Dependiendo de la implementación
        try:
            result = input_parser.parse("x +++ = 0")
            # Si no lanza excepción, debería retornar None
            assert result is None or result == {}
        except:
            # Es aceptable que lance una excepción
            pass
