"""
Тесты для вспомогательных модулей
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.utils.data_handler import DataHandler
from src.utils.visualization import Visualizer


def test_data_handler_init():
    """Тест инициализации обработчика данных."""
    handler = DataHandler()
    assert handler.project_dir == "data"
    print("✓ test_data_handler_init")


def test_data_handler_methods():
    """Тест методов обработчика данных."""
    handler = DataHandler()
    
    # Проверка наличия методов
    assert hasattr(handler, 'load_geojson')
    assert hasattr(handler, 'load_shapefile')
    assert hasattr(handler, 'load_json')
    assert hasattr(handler, 'save_geojson')
    assert hasattr(handler, 'save_json')
    assert hasattr(handler, 'merge_geodataframes')
    assert hasattr(handler, 'get_all_data')
    assert hasattr(handler, 'clear_data')
    print("✓ test_data_handler_methods")


def test_visualizer_init():
    """Тест инициализации визуализатора."""
    viz = Visualizer()
    assert viz.project_dir == "data"
    print("✓ test_visualizer_init")


def test_visualizer_methods():
    """Тест методов визуализатора."""
    viz = Visualizer()
    
    # Проверка наличия методов
    assert hasattr(viz, 'plot_green_zones')
    assert hasattr(viz, 'plot_hydrology')
    assert hasattr(viz, 'plot_ecosystem_services')
    assert hasattr(viz, 'plot_masterplan')
    assert hasattr(viz, 'get_all_figures')
    assert hasattr(viz, 'save_all_figures')
    print("✓ test_visualizer_methods")


if __name__ == "__main__":
    test_data_handler_init()
    test_data_handler_methods()
    test_visualizer_init()
    test_visualizer_methods()
    print("\nВсе тесты пройдены!")
