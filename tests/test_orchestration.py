"""
Тесты для главного скрипта оркестрации
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.orchestration import WaterGreenInfrastructureDesigner


def test_orchestration_init():
    """Тест инициализации главного проектировщика."""
    designer = WaterGreenInfrastructureDesigner()
    assert designer.project_dir == "data"
    assert hasattr(designer, 'data_handler')
    assert hasattr(designer, 'visualizer')
    assert hasattr(designer, 'site_analyzer')
    assert hasattr(designer, 'hydrology_analyzer')
    assert hasattr(designer, 'vegetation_analyzer')
    assert hasattr(designer, 'masterplan_designer')
    assert hasattr(designer, 'density_analyzer')
    assert hasattr(designer, 'tod_designer')
    assert hasattr(designer, 'street_designer')
    assert hasattr(designer, 'public_space_designer')
    assert hasattr(designer, 'architectural_designer')
    assert hasattr(designer, 'ecosystem_evaluator')
    assert hasattr(designer, 'sustainability_scorer')
    assert hasattr(designer, 'urban_calculator')
    assert hasattr(designer, 'cost_estimator')
    assert hasattr(designer, 'results')
    print("✓ test_orchestration_init")


def test_orchestration_methods():
    """Тест методов главного проектировщика."""
    designer = WaterGreenInfrastructureDesigner()
    
    # Проверка наличия методов
    assert hasattr(designer, 'run_full_workflow')
    assert hasattr(designer, '_run_site_analysis')
    assert hasattr(designer, '_run_hydrology_analysis')
    assert hasattr(designer, '_run_masterplan_design')
    assert hasattr(designer, '_run_detailed_design')
    assert hasattr(designer, '_run_evaluation')
    assert hasattr(designer, '_run_visualization')
    assert hasattr(designer, '_save_results')
    print("✓ test_orchestration_methods")


if __name__ == "__main__":
    test_orchestration_init()
    test_orchestration_methods()
    print("\nВсе тесты пройдены!")
