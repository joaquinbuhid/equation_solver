"""Sistema de logging centralizado para el proyecto"""
import logging
import sys
from pathlib import Path
from typing import Optional

class EquationSolverLogger:
    """Clase para gestionar logging del proyecto"""

    _instance: Optional[logging.Logger] = None

    @classmethod
    def get_logger(cls, name: str = "equation_solver") -> logging.Logger:
        """
        Obtiene o crea una instancia del logger

        Args:
            name: Nombre del logger (por defecto "equation_solver")

        Returns:
            Logger configurado
        """
        if cls._instance is None:
            cls._instance = cls._setup_logger(name)
        return cls._instance

    @classmethod
    def _setup_logger(cls, name: str) -> logging.Logger:
        """
        Configura el logger con formato y handlers

        Args:
            name: Nombre del logger

        Returns:
            Logger configurado
        """
        logger = logging.getLogger(name)
        logger.setLevel(logging.INFO)

        # Evitar duplicar handlers si ya existen
        if logger.handlers:
            return logger

        # Handler para consola
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.WARNING)  # Solo warnings y errores en consola

        # Handler para archivo
        log_dir = Path.home() / ".equation_solver_logs"
        log_dir.mkdir(exist_ok=True)
        file_handler = logging.FileHandler(log_dir / "solver.log")
        file_handler.setLevel(logging.DEBUG)  # Todo en archivo

        # Formato
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        console_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

        return logger


# Instancia global para importación directa
logger = EquationSolverLogger.get_logger()
