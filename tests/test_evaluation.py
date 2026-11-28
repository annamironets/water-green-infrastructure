"""
Тесты для модуля оценки проекта
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.evaluation.ecosystem_services_evaluator import EcosystemServicesEvaluator
from src.evaluation.sustainability_scorer import SustainabilityScorer
from src.evaluation.urban_calculator import UrbanCalculator
from src.evaluation.cost_estimator import CostEstimator


def test_ecosystem_services_evaluator_init():
    """Тест инициализации оценщика экосистемных услуг."""
    evaluator = EcosystemServicesEvaluator()
    assert evaluator.project_dir == "data"
    print("✓ test_ecosystem_services_evaluator_init")


def test_ecosystem_services_evaluator_methods():
    """Тест методов оценщика экосистемных услуг."""
    evaluator = EcosystemServicesEvaluator()
    
    # Проверка наличия методов
    assert hasattr(evaluator, 'evaluate_carbon_sequestration')
    assert hasattr(evaluator, 'evaluate_stormwater_management')
    assert hasattr(evaluator, 'evaluate_water_quality_improvement')
    assert hasattr(evaluator, 'evaluate_biodiversity_support')
    assert hasattr(evaluator, 'evaluate_shade_and_cooling')
    assert hasattr(evaluator, 'evaluate_all_ecosystem_services')
    assert hasattr(evaluator, 'get_all_results')
    assert hasattr(evaluator, 'save_results')
    print("✓ test_ecosystem_services_evaluator_methods")


def test_sustainability_scorer_init():
    """Тест инициализации оценщика устойчивости."""
    scorer = SustainabilityScorer()
    assert scorer.project_dir == "data"
    print("✓ test_sustainability_scorer_init")


def test_sustainability_scorer_methods():
    """Тест методов оценщика устойчивости."""
    scorer = SustainabilityScorer()
    
    # Проверка наличия методов
    assert hasattr(scorer, 'evaluate_leed')
    assert hasattr(scorer, 'evaluate_breeam')
    assert hasattr(scorer, 'calculate_sustainability_index')
    assert hasattr(scorer, 'get_all_results')
    assert hasattr(scorer, 'save_results')
    print("✓ test_sustainability_scorer_methods")


def test_urban_calculator_init():
    """Тест инициализации урбанистического калькулятора."""
    calculator = UrbanCalculator()
    assert calculator.project_dir == "data"
    print("✓ test_urban_calculator_init")


def test_urban_calculator_methods():
    """Тест методов урбанистического калькулятора."""
    calculator = UrbanCalculator()
    
    # Проверка наличия методов
    assert hasattr(calculator, 'calculate_far')
    assert hasattr(calculator, 'calculate_population_density')
    assert hasattr(calculator, 'calculate_parking_requirements')
    assert hasattr(calculator, 'calculate_accessibility')
    assert hasattr(calculator, 'get_all_results')
    assert hasattr(calculator, 'save_results')
    print("✓ test_urban_calculator_methods")


def test_cost_estimator_init():
    """Тест инициализации оценщика стоимости."""
    estimator = CostEstimator()
    assert estimator.project_dir == "data"
    print("✓ test_cost_estimator_init")


def test_cost_estimator_methods():
    """Тест методов оценщика стоимости."""
    estimator = CostEstimator()
    
    # Проверка наличия методов
    assert hasattr(estimator, 'estimate_green_infrastructure_cost')
    assert hasattr(estimator, 'estimate_water_infrastructure_cost')
    assert hasattr(estimator, 'estimate_operating_cost')
    assert hasattr(estimator, 'calculate_roi')
    assert hasattr(estimator, 'get_all_results')
    assert hasattr(estimator, 'save_results')
    print("✓ test_cost_estimator_methods")


if __name__ == "__main__":
    test_ecosystem_services_evaluator_init()
    test_ecosystem_services_evaluator_methods()
    test_sustainability_scorer_init()
    test_sustainability_scorer_methods()
    test_urban_calculator_init()
    test_urban_calculator_methods()
    test_cost_estimator_init()
    test_cost_estimator_methods()
    print("\nВсе тесты пройдены!")
