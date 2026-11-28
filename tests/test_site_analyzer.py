"""
Тесты для модуля анализа участка
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.analysis.site_analyzer import SiteAnalyzer


def test_site_analyzer_init():
    """Тест инициализации анализатора участка."""
    analyzer = SiteAnalyzer()
    assert analyzer.project_dir == "data"
    print("✓ test_site_analyzer_init")


def test_site_analyzer_methods():
    """Тест методов анализатора участка."""
    analyzer = SiteAnalyzer()
    
    # Проверка наличия методов
    assert hasattr(analyzer, 'load_dem')
    assert hasattr(analyzer, 'load_site_geometry')
    assert hasattr(analyzer, 'analyze_slope')
    assert hasattr(analyzer, 'analyze_flow_direction')
    assert hasattr(analyzer, 'delineate_watershed')
    assert hasattr(analyzer, 'analyze_vegetation')
    assert hasattr(analyzer, 'identify_green_infrastructure_zones')
    assert hasattr(analyzer, 'get_all_results')
    assert hasattr(analyzer, 'save_results')
    print("✓ test_site_analyzer_methods")


def test_site_analyzer_results_structure():
    """Тест структуры результатов анализа."""
    analyzer = SiteAnalyzer()
    
    # Запуск анализа (без реальных данных)
    slope = analyzer.analyze_slope()
    assert 'slope' in analyzer.analysis_results
    assert 'statistics' in analyzer.analysis_results['slope']
    print("✓ test_site_analyzer_results_structure")


if __name__ == "__main__":
    test_site_analyzer_init()
    test_site_analyzer_methods()
    test_site_analyzer_results_structure()
    print("\nВсе тесты пройдены!")
