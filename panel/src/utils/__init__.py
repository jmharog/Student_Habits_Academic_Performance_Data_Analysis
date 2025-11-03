"""
Módulo utils - Utilidades y configuración para la aplicación

Este módulo contiene:
- config.py: Configuración global (colores, labels, constantes)
- data_loader.py: Funciones para cargar y procesar datos
"""

from .config import PAGE_CONFIG, COLORS, LABELS, OPTIMAL_RANGES
from .data_loader import load_data, get_summary_stats, filter_data

__all__ = [
    'PAGE_CONFIG',
    'COLORS', 
    'LABELS',
    'OPTIMAL_RANGES',
    'load_data',
    'get_summary_stats',
    'filter_data'
]