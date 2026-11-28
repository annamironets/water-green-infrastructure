"""
Анализатор растительности
=========================

Модуль для анализа зелёной инфраструктуры и растительности.
"""

import numpy as np
import geopandas as gpd
from typing import Dict, List, Optional, Tuple
import os


class VegetationAnalyzer:
    """
    Класс для анализа растительности и зелёной инфраструктуры.
    
    Функционал:
    - Анализ существующей растительности
    - Планирование озеленения
    - Оценка затенения
    - Расчёт экосистемных услуг
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация анализатора растительности.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.vegetation_data = None
        self.canopy_data = None
        self.shade_data = None
        self.vegetation_results = {}
        
    def load_vegetation(self, vegetation_path: str) -> None:
        """
        Загрузка данных о растительности.
        
        Args:
            vegetation_path: Путь к файлу растительности (GeoJSON, Shapefile)
        """
        self.vegetation_data = gpd.read_file(vegetation_path)
        print(f"✓ Загружена растительность: {len(self.vegetation_data)} полигонов")
    
    def load_canopy_data(self, canopy_path: str) -> None:
        """
        Загрузка данных о древесном покрове.
        
        Args:
            canopy_path: Путь к файлу древесного покрова (GeoTIFF, Shapefile)
        """
        self.canopy_data = gpd.read_file(canopy_path)
        print(f"✓ Загружен древесный покров: {len(self.canopy_data)} полигонов")
    
    def calculate_canopy_coverage(self) -> Dict[str, any]:
        """
        Расчёт покрытия древесным покровом.
        
        Returns:
            Словарь с результатами расчёта покрытия
        """
        if self.canopy_data is None:
            raise ValueError("Данные о древесном покрове не загружены")
        
        # Расчёт общего покрытия
        total_canopy_area = self.canopy_data.geometry.area.sum()
        total_area = self.canopy_data.bounds.area
        
        canopy_coverage_percent = (total_canopy_area / total_area) * 100
        
        # Статистика по типам деревьев
        tree_types = self.canopy_data['tree_species'].value_counts()
        
        self.vegetation_results['canopy_coverage'] = {
            'total_canopy_area_m2': float(total_canopy_area),
            'total_area_m2': float(total_area),
            'canopy_coverage_percent': float(canopy_coverage_percent),
            'tree_types': tree_types.to_dict(),
            'mean_canopy_density': float(self.canopy_data['canopy_density'].mean()) if 'canopy_density' in self.canopy_data.columns else None
        }
        
        print(f"✓ Покрытие древесным покровом: {canopy_coverage_percent:.1f}%")
        return self.vegetation_results['canopy_coverage']
    
    def plan_street_trees(self, street_length: float, street_width: float, 
                          tree_spacing: float = 6.0, tree_diameter: float = 0.3) -> Dict[str, any]:
        """
        Планирование уличных деревьев.
        
        Args:
            street_length: Длина улицы (м)
            street_width: Ширина улицы (м)
            tree_spacing: Расстояние между деревьями (м)
            tree_diameter: Диаметр ствола дерева (м)
        
        Returns:
            Словарь с результатами планирования
        """
        # Количество деревьев
        trees_per_side = int(street_length / tree_spacing) + 1
        total_trees = trees_per_side * 2  # обе стороны
        
        # Площадь покрытия кроной (круг)
        crown_radius = tree_diameter * 3  # примерный радиус кроны
        crown_area = np.pi * crown_radius ** 2
        
        # Общая площадь покрытия
        total_crown_area = total_trees * crown_area
        
        # Затенение (упрощённо)
        shade_factor = min(1.0, total_crown_area / (street_length * street_width))
        
        self.vegetation_results['street_trees'] = {
            'street_length_m': street_length,
            'street_width_m': street_width,
            'tree_spacing_m': tree_spacing,
            'tree_diameter_m': tree_diameter,
            'trees_per_side': trees_per_side,
            'total_trees': total_trees,
            'crown_radius_m': crown_radius,
            'crown_area_m2': crown_area,
            'total_crown_area_m2': total_crown_area,
            'shade_factor': shade_factor,
            'estimated_shaded_area_m2': total_crown_area * shade_factor
        }
        
        print(f"✓ Планирование уличных деревьев: {total_trees} деревьев, затенение={shade_factor*100:.0f}%")
        return self.vegetation_results['street_trees']
    
    def estimate_cooling_effect(self, canopy_coverage: float, urban_density: float) -> Dict[str, any]:
        """
        Оценка охлаждающего эффекта.
        
        Args:
            canopy_coverage: Покрытие древесным покровом (%)
            urban_density: Плотность застройки (%)
        
        Returns:
            Словарь с результатами оценки охлаждения
        """
        # Упрощённая модель охлаждения
        cooling_effect = canopy_coverage * 0.5 - urban_density * 0.2
        
        # Температура поверхности (упрощённо)
        surface_temp_reduction = cooling_effect * 2  # °C
        
        self.vegetation_results['cooling_effect'] = {
            'canopy_coverage_percent': canopy_coverage,
            'urban_density_percent': urban_density,
            'cooling_effect_percent': cooling_effect,
            'surface_temp_reduction_c': surface_temp_reduction,
            'estimated_temp_reduction_c': min(5.0, surface_temp_reduction)  # макс. 5°C
        }
        
        print(f"✓ Охлаждающий эффект: снижение температуры на {min(5.0, surface_temp_reduction):.1f}°C")
        return self.vegetation_results['cooling_effect']
    
    def calculate_ecosystem_services(self, green_area: float, urban_area: float) -> Dict[str, any]:
        """
        Расчёт экосистемных услуг зелёной инфраструктуры.
        
        Args:
            green_area: Площадь зелёной инфраструктуры (м²)
            urban_area: Площадь городской территории (м²)
        
        Returns:
            Словарь с результатами расчёта экосистемных услуг
        """
        green_ratio = green_area / urban_area
        
        # Экосистемные услуги (приближённые значения)
        air_purification = green_ratio * 1000  # кг CO2/год
        stormwater_management = green_ratio * 50000  # м³/год
        heat_island_mitigation = green_ratio * 200  # кВт/год
        biodiversity_support = green_ratio * 50  # ед. биоразнообразия
        
        self.vegetation_results['ecosystem_services'] = {
            'green_area_m2': green_area,
            'urban_area_m2': urban_area,
            'green_ratio': green_ratio,
            'air_purification_kg_co2_per_year': air_purification,
            'stormwater_management_m3_per_year': stormwater_management,
            'heat_island_mitigation_kw_per_year': heat_island_mitigation,
            'biodiversity_support_units': biodiversity_support
        }
        
        print(f"✓ Экосистемные услуги рассчитаны")
        return self.vegetation_results['ecosystem_services']
    
    def identify_optimal_tree_species(self, climate_zone: str, soil_type: str, 
                                      exposure: str) -> List[Dict[str, any]]:
        """
        Идентификация оптимальных видов деревьев.
        
        Args:
            climate_zone: Климатическая зона
            soil_type: Тип почвы
            exposure: Освещённость (солнечная, полутень, тень)
        
        Returns:
            Список рекомендуемых видов деревьев
        """
        # База данных видов деревьев
        tree_database = {
            'Platanus × acerifolia': {
                'common_name': 'Липа городская',
                'max_height_m': 25,
                'crown_spread_m': 15,
                'root_depth_m': 3,
                'soil_tolerance': ['sandy', 'loam', 'clay'],
                'light_requirements': ['full_sun', 'partial_shade'],
                'drought_tolerance': 'high',
                'air_purification': 'high',
                'maintenance': 'medium'
            },
            'Acer platanoides': {
                'common_name': 'Клен платанолистный',
                'max_height_m': 20,
                'crown_spread_m': 12,
                'root_depth_m': 2.5,
                'soil_tolerance': ['loam', 'clay', 'sandy'],
                'light_requirements': ['full_sun', 'partial_shade'],
                'drought_tolerance': 'medium',
                'air_purification': 'high',
                'maintenance': 'low'
            },
            'Tilia × europaea': {
                'common_name': 'Липа мелколистная',
                'max_height_m': 25,
                'crown_spread_m': 15,
                'root_depth_m': 3,
                'soil_tolerance': ['loam', 'clay'],
                'light_requirements': ['full_sun', 'partial_shade'],
                'drought_tolerance': 'medium',
                'air_purification': 'high',
                'maintenance': 'low'
            },
            'Ulmus glabra': {
                'common_name': 'Вяз полелистный',
                'max_height_m': 30,
                'crown_spread_m': 18,
                'root_depth_m': 4,
                'soil_tolerance': ['loam', 'clay'],
                'light_requirements': ['full_sun'],
                'drought_tolerance': 'high',
                'air_purification': 'very_high',
                'maintenance': 'low'
            },
            'Carpinus betulus': {
                'common_name': 'Лещина',
                'max_height_m': 15,
                'crown_spread_m': 10,
                'root_depth_m': 2,
                'soil_tolerance': ['loam', 'clay', 'sandy'],
                'light_requirements': ['full_sun', 'partial_shade', 'shade'],
                'drought_tolerance': 'medium',
                'air_purification': 'medium',
                'maintenance': 'low'
            }
        }
        
        # Фильтрация по критериям
        recommended_trees = []
        
        for species, data in tree_database.items():
            # Проверка почвы
            if soil_type not in data['soil_tolerance']:
                continue
            
            # Проверка освещённости
            if exposure not in data['light_requirements']:
                continue
            
            recommended_trees.append({
                'species': species,
                'common_name': data['common_name'],
                'max_height_m': data['max_height_m'],
                'crown_spread_m': data['crown_spread_m'],
                'root_depth_m': data['root_depth_m'],
                'air_purification': data['air_purification'],
                'maintenance': data['maintenance']
            })
        
        # Сортировка по качеству очистки воздуха
        air_purification_order = {'very_high': 0, 'high': 1, 'medium': 2, 'low': 3}
        recommended_trees.sort(key=lambda x: air_purification_order.get(x['air_purification'], 4))
        
        self.vegetation_results['recommended_trees'] = recommended_trees
        
        print(f"✓ Рекомендуемые виды деревьев: {len(recommended_trees)} видов")
        return recommended_trees
    
    def get_all_results(self) -> Dict[str, any]:
        """Получение всех результатов анализа растительности."""
        return self.vegetation_results.copy()
    
    def save_results(self, output_path: str) -> None:
        """Сохранение результатов анализа растительности."""
        import json
        results = self.get_all_results()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Результаты анализа растительности сохранены в {output_path}")


if __name__ == "__main__":
    print("Vegetation Analyzer инициализирован")
    print("Используйте методы для анализа растительности:")
    print("  - load_vegetation('vegetation.shp')")
    print("  - load_canopy_data('canopy.shp')")
    print("  - calculate_canopy_coverage()")
    print("  - plan_street_trees(length, width, spacing, diameter)")
    print("  - estimate_cooling_effect(canopy_coverage, urban_density)")
    print("  - calculate_ecosystem_services(green_area, urban_area)")
    print("  - identify_optimal_tree_species(climate_zone, soil_type, exposure)")
