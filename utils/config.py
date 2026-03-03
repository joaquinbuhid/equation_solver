"""Sistema de configuración centralizado"""
import yaml
from pathlib import Path
from typing import Any, Dict, Optional
from utils.logger import logger


class Config:
    """
    Gestor de configuración del proyecto.

    Carga y gestiona la configuración desde config.yaml.
    """

    _instance: Optional['Config'] = None
    _config: Dict[str, Any] = {}

    def __new__(cls):
        """Singleton para asegurar una sola instancia de configuración"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._load_config()
        return cls._instance

    def _load_config(self) -> None:
        """Carga la configuración desde el archivo YAML"""
        config_path = Path(__file__).parent.parent / "config.yaml"

        try:
            if config_path.exists():
                with open(config_path, 'r', encoding='utf-8') as f:
                    self._config = yaml.safe_load(f) or {}
                logger.info(f"Configuración cargada desde {config_path}")
            else:
                logger.warning(f"Archivo de configuración no encontrado: {config_path}")
                self._config = self._get_defaults()
        except Exception as e:
            logger.error(f"Error al cargar configuración: {e}")
            self._config = self._get_defaults()

    def _get_defaults(self) -> Dict[str, Any]:
        """Retorna valores por defecto si no hay archivo de configuración"""
        return {
            'plotting': {
                'figsize': {'width': 10, 'height': 6},
                'num_points': 1000,
                'range_padding': 5,
                'dpi': 100,
                'format': 'png'
            },
            'calculation': {
                'precision': 10,
                'max_iterations': 1000,
                'tolerance': 1e-10,
                'auto_simplify': True
            },
            'output': {
                'show_steps': True,
                'number_format': 'exact',
                'decimal_places': 6,
                'show_verification': True,
                'auto_plot': True,
                'plot_open_method': 'auto'  # 'auto', 'termux', 'browser', 'ask'
            },
            'interface': {
                'language': 'es',
                'theme': 'cyan',
                'show_banner': True,
                'show_concepts_guide': False,
                'panel_width': 80
            },
            'logging': {
                'level': 'INFO',
                'save_to_file': True,
                'log_dir': '~/.equation_solver_logs'
            }
        }

    def get(self, key: str, default: Any = None) -> Any:
        """
        Obtiene un valor de configuración usando notación de puntos.

        Args:
            key: Clave en notación de puntos (ej: "plotting.figsize.width")
            default: Valor por defecto si no se encuentra la clave

        Returns:
            Valor de configuración o default

        Examples:
            >>> config = Config()
            >>> config.get('plotting.figsize.width')
            10
            >>> config.get('plotting.dpi')
            100
        """
        keys = key.split('.')
        value = self._config

        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default

        return value

    def set(self, key: str, value: Any) -> None:
        """
        Establece un valor de configuración (solo en memoria, no persiste).

        Args:
            key: Clave en notación de puntos
            value: Nuevo valor
        """
        keys = key.split('.')
        config = self._config

        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]

        config[keys[-1]] = value
        logger.debug(f"Configuración actualizada: {key} = {value}")

    def reload(self) -> None:
        """Recarga la configuración desde el archivo"""
        self._load_config()
        logger.info("Configuración recargada")

    def get_all(self) -> Dict[str, Any]:
        """Retorna toda la configuración"""
        return self._config.copy()

    # Atajos para valores comunes
    @property
    def figsize(self) -> tuple:
        """Tamaño de figura para gráficas"""
        width = self.get('plotting.figsize.width', 10)
        height = self.get('plotting.figsize.height', 6)
        return (width, height)

    @property
    def num_points(self) -> int:
        """Número de puntos para graficar"""
        return self.get('plotting.num_points', 1000)

    @property
    def range_padding(self) -> int:
        """Padding alrededor de soluciones en gráficas"""
        return self.get('plotting.range_padding', 5)

    @property
    def precision(self) -> int:
        """Precisión numérica"""
        return self.get('calculation.precision', 10)

    @property
    def decimal_places(self) -> int:
        """Lugares decimales para mostrar"""
        return self.get('output.decimal_places', 6)

    @property
    def show_steps(self) -> bool:
        """Mostrar pasos intermedios"""
        return self.get('output.show_steps', True)

    @property
    def auto_plot(self) -> bool:
        """Generar gráficas automáticamente"""
        return self.get('output.auto_plot', True)

    @property
    def language(self) -> str:
        """Idioma de la interfaz"""
        return self.get('interface.language', 'es')

    @property
    def theme(self) -> str:
        """Tema de colores"""
        return self.get('interface.theme', 'cyan')

    @property
    def plot_open_method(self) -> str:
        """Método para abrir gráficas (auto, termux, browser, ask)"""
        return self.get('output.plot_open_method', 'auto')


# Instancia global
config = Config()
