"""
Анализатор плотности застройки
==============================

Модуль для анализа и расчёта плотности застройки.
"""

import numpy as np
import geopandas as gpd
from typing import Dict, List, Optional, Tuple
import os


class DensityAnalyzer:
    """
    Класс для анализа плотности застройки.
    
    Функционал:
    - Расчёт плотности застройки (FAR, Floor Area Ratio)
    - Анализ плотности населения
    - Оценка доступности инфраструктуры
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация анализатора плотности.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.building_data = None
        self.site_geometry = None
        self.density_results = {}
        
    def load_building_data(self, building_path: str) -> None:
        """
        Загрузка данных о зданиях.
        
        Args:
            building_path: Путь к файлу зданий (GeoJSON, Shapefile)
        """
        self.building_data = gpd.read_file(building_path)
        print(f"✓ Загружены данные о зданиях: {len(self.building_data)} зданий")
    
    def load_site_geometry(self, geometry_path: str) -> None:
        """
        Загрузка геометрии участка.
        
        Args:
            geometry_path: Путь к файлу геометрии (GeoJSON, Shapefile)
        """
        if geometry_path.endswith('.geojson'):
            self.site_geometry = gpd.read_file(geometry_path)
        else:
            self.site_geometry = gpd.read_file(geometry_path)
        print(f"✓ Загружена геометрия участка: {len(self.site_geometry)} полигонов")
    
    def calculate_far(self) -> Dict[str, any]:
        """
        Расчёт коэффициента этажности (FAR - Floor Area Ratio).
        
        FAR = Общая площадь этажей / Площадь участка
        
        Returns:
            Словарь с результатами расчёта FAR
        """
        if self.building_data is None:
            raise ValueError("Данные о зданиях не загружены")
        
        # Расчёт общей площади этажей
        total_floor_area = self.building_data.geometry.area.sum()
        
        # Площадь участка
        if self.site_geometry is not None:
            site_area = self.site_geometry.geometry.area.sum()
        else:
            site_area = total_floor_area  # fallback
        
        # FAR
        far = total_floor_area / site_area
        
        # Классификация FAR
        far_category = 'low' if far < 1.0 else 'medium' if far < 2.0 else 'high'
        
        self.density_results['far'] = {
            'total_floor_area_m2': float(total_floor_area),
            'site_area_m2': float(site_area),
            'far': float(far),
            'far_category': far_category,
            'formula': 'FAR = Total Floor Area / Site Area'
        }
        
        print(f"✓ FAR рассчитан: {far:.2f} ({far_category})")
        return self.density_results['far']
    
    def calculate_population_density(self, population_data: gpd.GeoDataFrame) -> Dict[str, any]:
        """
        Расчёт плотности населения.
        
        Args:
            population_data: Данные о населении (GeoDataFrame с колонкой population)
        
        Returns:
            Словарь с результатами расчёта плотности населения
        """
        if population_data is None:
            raise ValueError("Данные о населении не загружены")
        
        # Расчёт плотности населения
        total_population = population_data['population'].sum()
        total_area = population_data.geometry.area.sum()
        
        population_density = total_population / total_area
        
        self.density_results['population_density'] = {
            'total_population': int(total_population),
            'total_area_m2': float(total_area),
            'population_density_per_ha': float(total_population / (total_area / 10000)),
            'population_density_per_km2': float(total_population / (total_area / 1000000))
        }
        
        print(f"✓ Плотность населения рассчитана: {population_density_per_ha:.1f} чел/га")
        return self.density_results['population_density']
    
    def calculate_building_coverage(self) -> Dict[str, any]:
        """
        Расчёт коэффициента застройки (Building Coverage Ratio).
        
        Returns:
            Словарь с результатами расчёта
        """
        if self.building_data is None:
            raise ValueError("Данные о зданиях не загружены")
        
        # Площадь застройки
        building_footprint_area = self.building_data.geometry.area.sum()
        
        # Площадь участка
        if self.site_geometry is not None:
            site_area = self.site_geometry.geometry.area.sum()
        else:
            site_area = building_footprint_area
        
        # Коэффициент застройки
        coverage_ratio = building_footprint_area / site_area
        
        self.density_results['building_coverage'] = {
            'building_footprint_area_m2': float(building_footprint_area),
            'site_area_m2': float(site_area),
            'coverage_ratio': float(coverage_ratio),
            'coverage_percent': float(coverage_ratio * 100)
        }
        
        print(f"✓ Коэффициент застройки рассчитан: {coverage_ratio*100:.1f}%")
        return self.density_results['building_coverage']
    
    def analyze_mixed_use_programming(self) -> Dict[str, any]:
        """
        Анализ смешанного использования.
        
        Returns:
            Словарь с результатами анализа смешанного использования
        """
        if self.building_data is None:
            raise ValueError("Данные о зданиях не загружены")
        
        # Классификация по типам использования
        use_types = self.building_data['use_type'].value_counts()
        
        # Расчёт доли каждого типа
        total_area = self.building_data.geometry.area.sum()
        
        use_distribution = {}
        for use_type, area in use_types.items():
            use_distribution[use_type] = {
                'area_m2': float(area),
                'percent': float(area / total_area * 100)
            }
        
        self.density_results['mixed_use'] = {
            'use_types': use_types.to_dict(),
            'use_distribution': use_distribution,
            'diversity_index': len(use_types)  # простой индекс разнообразия
        }
        
        print(f"✓ Смешанное использование проанализировано: {len(use_types)} типов")
        return self.density_results['mixed_use']
    
    def get_all_results(self) -> Dict[str, any]:
        """Получение всех результатов анализа плотности."""
        return self.density_results.copy()
    
    def save_results(self, output_path: str) -> None:
        """Сохранение результатов анализа плотности."""
        import json
        results = self.get_all_results()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Результаты анализа плотности сохранены в {output_path}")


if __name__ == "__main__":
    print("Density Analyzer инициализирован")
    print("Используйте методы для анализа плотности:")
    print("  - load_building_data('buildings.shp')")
    print("  - load_site_geometry('site.geojson')")
    print("  - calculate_far()")
    print("  - calculate_population_density(population_data)")
    print("  - calculate_building_coverage()")
    print("  - analyze_mixed_use_programming()")
