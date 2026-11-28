"""
Тесты для модуля проектирования генерального плана
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.masterplan.masterplan_designer import MasterplanDesigner
from src.masterplan.density_analyzer import DensityAnalyzer
from src.masterplan.tod_designer import TODDesigner


def test_masterplan_designer_init():
    """Тест инициализации проектировщика генерального плана."""
    designer = MasterplanDesigner()
    assert designer.project_dir == "data"
    print("✓ test_masterplan_designer_init")


def test_masterplan_designer_methods():
    """Тест методов проектировщика генерального плана."""
    designer = MasterplanDesigner()
    
    # Проверка наличия методов
    assert hasattr(designer, 'load_site_geometry')
    assert hasattr(designer, 'create_green_infrastructure_zones')
    assert hasattr(designer, 'distribute_zones')
    assert hasattr(designer, 'optimize_water_infrastructure')
    assert hasattr(designer, 'create_masterplan')
    assert hasattr(designer, 'export_masterplan')
    assert hasattr(designer, 'get_all_results')
    assert hasattr(designer, 'save_results')
    print("✓ test_masterplan_designer_methods")


def test_density_analyzer_init():
    """Тест инициализации анализатора плотности."""
    analyzer = DensityAnalyzer()
    assert analyzer.project_dir == "data"
    print("✓ test_density_analyzer_init")


def test_tod_designer_init():
    """Тест инициализации проектировщика TOD."""
    designer = TODDesigner()
    assert designer.project_dir == "data"
    print("✓ test_tod_designer_init")


if __name__ == "__main__":
    test_masterplan_designer_init()
    test_masterplan_designer_methods()
    test_density_analyzer_init()
    test_tod_designer_init()
    print("\nВсе тесты пройдены!")
