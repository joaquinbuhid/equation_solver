"""Configuración de pytest y fixtures compartidos"""
import pytest
import sympy as sp
import sys
from pathlib import Path

# Agregar el directorio raíz al path
root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))


@pytest.fixture
def sample_symbols():
    """Variables simbólicas comunes para tests"""
    x = sp.Symbol('x')
    y = sp.Symbol('y')
    z = sp.Symbol('z')
    return {'x': x, 'y': y, 'z': z}


@pytest.fixture
def linear_solver():
    """Instancia de LinearSolver"""
    from solvers.linear_solver import LinearSolver
    return LinearSolver()


@pytest.fixture
def quadratic_solver():
    """Instancia de QuadraticSolver"""
    from solvers.quadratic_solver import QuadraticSolver
    return QuadraticSolver()


@pytest.fixture
def cubic_solver():
    """Instancia de CubicSolver"""
    from solvers.cubic_solver import CubicSolver
    return CubicSolver()


@pytest.fixture
def input_parser():
    """Instancia de InputParser"""
    from parser.input_parser import InputParser
    return InputParser()


@pytest.fixture
def equation_classifier():
    """Instancia de EquationClassifier"""
    from parser.equation_classifier import EquationClassifier
    return EquationClassifier()


@pytest.fixture
def temp_output_dir(tmp_path):
    """Directorio temporal para archivos de salida"""
    output_dir = tmp_path / "output"
    output_dir.mkdir()
    return output_dir


@pytest.fixture(autouse=True)
def cleanup_graphs():
    """Limpia archivos de gráficas después de cada test"""
    yield
    # Cleanup después del test
    import glob
    for graph_file in glob.glob("equation_plot_*.png"):
        try:
            Path(graph_file).unlink()
        except OSError:
            pass


def pytest_configure(config):
    """Configuración inicial de pytest"""
    config.addinivalue_line(
        "markers", "unit: marca tests como unitarios"
    )
    config.addinivalue_line(
        "markers", "integration: marca tests como de integración"
    )
