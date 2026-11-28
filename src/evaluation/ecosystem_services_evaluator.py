"""
Оценщик экосистемных услуг
===========================

Модуль для оценки экосистемных услуг водно-зелёной инфраструктуры.
"""

import numpy as np
import geopandas as gpd
from typing import Dict, List, Optional, Tuple
import os


class EcosystemServicesEvaluator:
    """
    Класс для оценки экосистемных услуг.
    
    Функционал:
    - Оценка углеродного секвестрации
    - Оценка управления ливневыми стоками
    - Оценка качества воды
    - Оценка биоразнообразия
    - Оценка затенения и охлаждения
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация оценщика экосистемных услуг.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.green_infrastructure_data = None
        self.ecosystem_results = {}
        
    def evaluate_carbon_sequestration(self, 
                                      green_area: float,
                                      tree_density: float = 10.0,  # деревьев на гектар
                                      carbon_sequestration_rate: float = 15.0) -> Dict[str, any]:
        """
        Оценка углеродного секвестрации.
        
        Args:
            green_area: Площадь зелёной инфраструктуры (м²)
            tree_density: Плотность деревьев (деревьев/га)
            carbon_sequestration_rate: Скорость секвестрации (кг CO2/год/дерево)
        
        Returns:
            Словарь с результатами оценки углеродного секвестрации
        """
        # Количество деревьев
        num_trees = green_area / 10000 * tree_density
        
        # Общая секвестрация углерода
        total_carbon_sequestration = num_trees * carbon_sequestration_rate
        
        # Эквивалент выбросов (приблизительно 1.5 кг CO2 эквивалент 1 кг CO2)
        co2_equivalent = total_carbon_sequestration * 1.5
        
        self.ecosystem_results['carbon_sequestration'] = {
            'green_area_m2': green_area,
            'tree_density_per_ha': tree_density,
            'num_trees': int(num_trees),
            'carbon_sequestration_rate_kg_co2_per_tree_per_year': carbon_sequestration_rate,
            'total_carbon_sequestration_kg_co2_per_year': total_carbon_sequestration,
            'co2_equivalent_kg_co2_per_year': co2_equivalent,
            'trees_per_hectare': tree_density
        }
        
        print(f"✓ Углеродный секвест: {total_carbon_sequestration:.0f} кг CO2/год")
        return self.ecosystem_results['carbon_sequestration']
    
    def evaluate_stormwater_management(self, 
                                       green_area: float,
                                       infiltration_capacity: float = 0.0001,  # 1/с
                                       rainfall_intensity: float = 0.05) -> Dict[str, any]:
        """
        Оценка управления ливневыми стоками.
        
        Args:
            green_area: Площадь зелёной инфраструктуры (м²)
            infiltration_capacity: Способность инфильтрации (1/с)
            rainfall_intensity: Интенсивность осадков (м/с)
        
        Returns:
            Словарь с результатами оценки управления ливневыми стоками
        """
        # Объём задерживаемой воды
        water_retention_volume = green_area * infiltration_capacity / rainfall_intensity
        
        # Объём в литрах
        water_retention_liters = water_retention_volume * 1000
        
        # Процентное снижение стока (приблизительно 60% для зелёной инфраструктуры)
        stormwater_reduction_percent = 0.6
        
        self.ecosystem_results['stormwater_management'] = {
            'green_area_m2': green_area,
            'infiltration_capacity': infiltration_capacity,
            'rainfall_intensity_m_per_s': rainfall_intensity,
            'water_retention_volume_m3': water_retention_volume,
            'water_retention_liters': water_retention_liters,
            'stormwater_reduction_percent': stormwater_reduction_percent * 100
        }
        
        print(f"✓ Управление ливневыми стоками: {water_retention_liters:.0f} л/год")
        return self.ecosystem_results['stormwater_management']
    
    def evaluate_water_quality_improvement(self, 
                                           wetland_area: float,
                                           pollution_load: float = 100.0) -> Dict[str, any]:
        """
        Оценка улучшения качества воды.
        
        Args:
            wetland_area: Площадь водно-болотных угодий (м²)
            pollution_load: Загрузка загрязняющими веществами (кг/год)
        
        Returns:
            Словарь с результатами оценки улучшения качества воды
        """
        # Эффективность очистки (приблизительно 60-70%)
        purification_efficiency = 0.65
        
        # Очищаемые вещества
        pollutants = {
            'suspended_solids': {'efficiency': 0.7, 'unit': 'kg/year'},
            'nitrogen': {'efficiency': 0.5, 'unit': 'kg/year'},
            'phosphorus': {'efficiency': 0.4, 'unit': 'kg/year'},
            'heavy_metals': {'efficiency': 0.3, 'unit': 'kg/year'}
        }
        
        # Расчёт очистки по каждому типу загрязнителей
        cleaned_pollutants = {}
        for pollutant, config in pollutants.items():
            cleaned = pollution_load * config['efficiency']
            cleaned_pollutants[pollutant] = {
                'efficiency': config['efficiency'],
                'cleaned_amount': cleaned,
                'unit': config['unit']
            }
        
        self.ecosystem_results['water_quality'] = {
            'wetland_area_m2': wetland_area,
            'pollution_load_kg_per_year': pollution_load,
            'purification_efficiency': purification_efficiency,
            'cleaned_pollutants': cleaned_pollutants
        }
        
        print(f"✓ Улучшение качества воды: очистка {pollution_load:.0f} кг/год")
        return self.ecosystem_results['water_quality']
    
    def evaluate_biodiversity_support(self, 
                                       green_area: float,
                                       habitat_connectivity: float = 0.8) -> Dict[str, any]:
        """
        Оценка поддержки биоразнообразия.
        
        Args:
            green_area: Площадь зелёной инфраструктуры (м²)
            habitat_connectivity: Связность местообитаний (0-1)
        
        Returns:
            Словарь с результатами оценки поддержки биоразнообразия
        """
        # Индекс биоразнообразия (упрощённо)
        biodiversity_index = green_area / 10000 * habitat_connectivity * 0.5
        
        # Поддерживаемые виды (приблизительно)
        supported_species = int(biodiversity_index * 10)
        
        # Типы местообитаний
        habitat_types = {
            'birds': {'count': int(supported_species * 0.3), 'description': 'Птицы'},
            'insects': {'count': int(supported_species * 0.4), 'description': 'Насекомые'},
            'mammals': {'count': int(supported_species * 0.1), 'description': 'Млекопитающие'},
            'amphibians': {'count': int(supported_species * 0.1), 'description': 'Амфибии'},
            'reptiles': {'count': int(supported_species * 0.1), 'description': 'Рептилии'}
        }
        
        self.ecosystem_results['biodiversity'] = {
            'green_area_m2': green_area,
            'habitat_connectivity': habitat_connectivity,
            'biodiversity_index': biodiversity_index,
            'supported_species_estimate': supported_species,
            'habitat_types': habitat_types
        }
        
        print(f"✓ Поддержка биоразнообразия: {supported_species} видов")
        return self.ecosystem_results['biodiversity']
    
    def evaluate_shade_and_cooling(self, 
                                    canopy_coverage: float,
                                    urban_density: float) -> Dict[str, any]:
        """
        Оценка затенения и охлаждения.
        
        Args:
            canopy_coverage: Покрытие древесным покровом (%)
            urban_density: Плотность застройки (%)
        
        Returns:
            Словарь с результатами оценки затенения и охлаждения
        """
        # Охлаждающий эффект (упрощённая модель)
        cooling_effect = canopy_coverage * 0.5 - urban_density * 0.2
        
        # Снижение температуры поверхности
        surface_temp_reduction = cooling_effect * 2
        
        # Энергосбережение (охлаждение зданий)
        energy_savings_percent = canopy_coverage * 0.15
        
        self.ecosystem_results['shade_and_cooling'] = {
            'canopy_coverage_percent': canopy_coverage,
            'urban_density_percent': urban_density,
            'cooling_effect_percent': cooling_effect,
            'surface_temp_reduction_c': surface_temp_reduction,
            'energy_savings_percent': energy_savings_percent * 100,
            'estimated_temp_reduction_c': min(5.0, surface_temp_reduction)
        }
        
        print(f"✓ Затенение и охлаждение: снижение температуры на {min(5.0, surface_temp_reduction):.1f}°C")
        return self.ecosystem_results['shade_and_cooling']
    
    def evaluate_all_ecosystem_services(self, 
                                         green_area: float,
                                         wetland_area: float,
                                         canopy_coverage: float,
                                         urban_density: float,
                                         tree_density: float = 10.0,
                                         infiltration_capacity: float = 0.0001,
                                         pollution_load: float = 100.0,
                                         habitat_connectivity: float = 0.8) -> Dict[str, any]:
        """
        Комплексная оценка всех экосистемных услуг.
        
        Args:
            green_area: Площадь зелёной инфраструктуры (м²)
            wetland_area: Площадь водно-болотных угодий (м²)
            canopy_coverage: Покрытие древесным покровом (%)
            urban_density: Плотность застройки (%)
            tree_density: Плотность деревьев (деревьев/га)
            infiltration_capacity: Способность инфильтрации (1/с)
            pollution_load: Загрузка загрязняющими веществами (кг/год)
            habitat_connectivity: Связность местообитаний (0-1)
        
        Returns:
            Словарь с результатами комплексной оценки
        """
        # Оценка каждой услуги
        carbon = self.evaluate_carbon_sequestration(green_area, tree_density)
        stormwater = self.evaluate_stormwater_management(green_area, infiltration_capacity)
        water_quality = self.evaluate_water_quality_improvement(wetland_area, pollution_load)
        biodiversity = self.evaluate_biodiversity_support(green_area, habitat_connectivity)
        cooling = self.evaluate_shade_and_cooling(canopy_coverage, urban_density)
        
        # Объединение результатов
        self.ecosystem_results['all_services'] = {
            'carbon_sequestration': carbon,
            'stormwater_management': stormwater,
            'water_quality': water_quality,
            'biodiversity': biodiversity,
            'shade_and_cooling': cooling
        }
        
        print(f"✓ Комплексная оценка экосистемных услуг завершена")
        return self.ecosystem_results['all_services']
    
    def get_all_results(self) -> Dict[str, any]:
        """Получение всех результатов оценки экосистемных услуг."""
        return self.ecosystem_results.copy()
    
    def save_results(self, output_path: str) -> None:
        """Сохранение результатов оценки экосистемных услуг."""
        import json
        results = self.get_all_results()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Результаты оценки экосистемных услуг сохранены в {output_path}")


if __name__ == "__main__":
    print("Ecosystem Services Evaluator инициализирован")
    print("Используйте методы для оценки экосистемных услуг:")
    print("  - evaluate_carbon_sequestration(green_area, tree_density, carbon_sequestration_rate)")
    print("  - evaluate_stormwater_management(green_area, infiltration_capacity, rainfall_intensity)")
    print("  - evaluate_water_quality_improvement(wetland_area, pollution_load)")
    print("  - evaluate_biodiversity_support(green_area, habitat_connectivity)")
    print("  - evaluate_shade_and_cooling(canopy_coverage, urban_density)")
    print("  - evaluate_all_ecosystem_services(green_area, wetland_area, canopy_coverage, urban_density, ...)")
