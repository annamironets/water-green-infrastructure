"""
Тесты для модуля детального проектирования
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.detailed.street_designer import StreetDesigner
from src.detailed.public_space_designer import PublicSpaceDesigner
from src.detailed.architectural_designer import ArchitecturalDesigner


def test_street_designer_init():
    """Тест инициализации проектировщика улиц."""
    designer = StreetDesigner()
    assert designer.project_dir == "data"
    print("✓ test_street_designer_init")


def test_street_designer_methods():
    """Тест методов проектировщика улиц."""
    designer = StreetDesigner()
    
    # Проверка наличия методов
    assert hasattr(designer, 'load_street_geometry')
    assert hasattr(designer, 'design_street_cross_section')
    assert hasattr(designer, 'plan_street_trees')
    assert hasattr(designer, 'design_rain_gardens')
    assert hasattr(designer, 'design_bioswale')
    assert hasattr(designer, 'calculate_shade_coverage')
    assert hasattr(designer, 'get_all_results')
    assert hasattr(designer, 'save_results')
    print("✓ test_street_designer_methods")


def test_public_space_designer_init():
    """Тест инициализации проектировщика общественных пространств."""
    designer = PublicSpaceDesigner()
    assert designer.project_dir == "data"
    print("✓ test_public_space_designer_init")


def test_public_space_designer_methods():
    """Тест методов проектировщика общественных пространств."""
    designer = PublicSpaceDesigner()
    
    # Проверка наличия методов
    assert hasattr(designer, 'load_space_geometry')
    assert hasattr(designer, 'design_park')
    assert hasattr(designer, 'design_wetland')
    assert hasattr(designer, 'design_plaza')
    assert hasattr(designer, 'design_walking_path')
    assert hasattr(designer, 'get_all_results')
    assert hasattr(designer, 'save_results')
    print("✓ test_public_space_designer_methods")


def test_architectural_designer_init():
    """Тест инициализации проектировщика архитектурных объектов."""
    designer = ArchitecturalDesigner()
    assert designer.project_dir == "data"
    print("✓ test_architectural_designer_init")


def test_architectural_designer_methods():
    """Тест методов проектировщика архитектурных объектов."""
    designer = ArchitecturalDesigner()
    
    # Проверка наличия методов
    assert hasattr(designer, 'load_building_data')
    assert hasattr(designer, 'calculate_space_program')
    assert hasattr(designer, 'calculate_parking_capacity')
    assert hasattr(designer, 'parametric_building_design')
    assert hasattr(designer, 'export_to_ifc')
    assert hasattr(designer, 'export_to_dwg')
    assert hasattr(designer, 'export_to_geojson')
    assert hasattr(designer, 'get_all_results')
    assert hasattr(designer, 'save_results')
    print("✓ test_architectural_designer_methods")


if __name__ == "__main__":
    test_street_designer_init()
    test_street_designer_methods()
    test_public_space_designer_init()
    test_public_space_designer_methods()
    test_architectural_designer_init()
    test_architectural_designer_methods()
    print("\nВсе тесты пройдены!")
