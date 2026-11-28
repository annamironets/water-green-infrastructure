"""
Гидрологический анализатор
===========================

Модуль для гидрологического анализа водно-зелёной инфраструктуры.
"""

import numpy as np
import geopandas as gpd
from typing import Dict, List, Optional, Tuple
import os


class HydrologyAnalyzer:
    """
    Класс для гидрологического анализа водно-зелёной инфраструктуры.
    
    Функционал:
    - Моделирование ливневых стоков
    - Оценка пиковых расходов
    - Анализ инфильтрации
    - Расчёт времени концентрации
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация гидрологического анализатора.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.dem_data = None
        self.lcu_data = None  # Land Use Classification
        self.soil_data = None
        self.hydrology_results = {}
        
    def load_dem(self, dem_path: str) -> None:
        """Загрузка DEM."""
        from rasterio import open as rio_open
        with rio_open(dem_path) as src:
            self.dem_data = src.read(1)
            self.dem_crs = src.crs
            self.dem_profile = src.profile
            print(f"✓ Загружен DEM для гидрологического анализа")
    
    def load_land_use(self, lcu_path: str) -> None:
        """
        Загрузка классификации землепользования.
        
        Args:
            lcu_path: Путь к файлу LCU (GeoJSON, Shapefile)
        """
        self.lcu_data = gpd.read_file(lcu_path)
        print(f"✓ Загружена классификация землепользования: {len(self.lcu_data)} полигонов")
    
    def load_soil_data(self, soil_path: str) -> None:
        """
        Загрузка данных о почвах.
        
        Args:
            soil_path: Путь к файлу почв (GeoTIFF, Shapefile)
        """
        self.soil_data = gpd.read_file(soil_path)
        print(f"✓ Загружены данные о почвах: {len(self.soil_data)} полигонов")
    
    def calculate_runoff_coefficient(self) -> Dict[str, any]:
        """
        Расчёт коэффициентов стока для разных типов землепользования.
        
        Returns:
            Словарь с коэффициентами стока
        """
        if self.lcu_data is None:
            raise ValueError("LCU не загружен. Используйте load_land_use()")
        
        # Коэффициенты стока по типам землепользования (USDA NRCS)
        runoff_coeffs = {
            'residential_low_density': 0.35,
            'residential_medium_density': 0.45,
            'residential_high_density': 0.60,
            'commercial': 0.70,
            'industrial': 0.80,
            'park': 0.25,
            'forest': 0.20,
            'wetland': 0.15,
            'agricultural': 0.30,
            'grassland': 0.25
        }
        
        # Применение коэффициентов
        lcu_with_coeffs = self.lcu_data.copy()
        lcu_with_coeffs['runoff_coefficient'] = lcu_with_coeffs['land_use'].map(runoff_coeffs)
        
        # Средний коэффициент стока
        mean_runoff_coeff = lcu_with_coeffs['runoff_coefficient'].mean()
        
        self.hydrology_results['runoff_coefficients'] = {
            'coefficients': runoff_coeffs,
            'mean_runoff_coefficient': float(mean_runoff_coeff),
            'lcu_with_coeffs': lcu_with_coeffs
        }
        
        print(f"✓ Коэффициенты стока рассчитаны: средний={mean_runoff_coeff:.2f}")
        return self.hydrology_results['runoff_coefficients']
    
    def calculate_rational_method(self, rainfall_intensity: float, drainage_area: float) -> Dict[str, any]:
        """
        Расчёт пикового расхода методом рациональным.
        
        Q = C * i * A
        
        Args:
            rainfall_intensity: Интенсивность осадков (мм/ч)
            drainage_area: Площадь водосбора (га)
        
        Returns:
            Словарь с результатами расчёта
        """
        if 'runoff_coefficients' not in self.hydrology_results:
            self.calculate_runoff_coefficient()
        
        runoff_coeff = self.hydrology_results['runoff_coefficients']['mean_runoff_coefficient']
        
        # Перевод единиц
        area_m2 = drainage_area * 10000  # га -> м²
        runoff_coefficient = runoff_coeff / 100  # % -> коэффициент
        
        # Пиковый расход (м³/с)
        peak_discharge = runoff_coefficient * rainfall_intensity * area_m2 / 3600
        
        self.hydrology_results['rational_method'] = {
            'rainfall_intensity_mm_per_hour': rainfall_intensity,
            'drainage_area_ha': drainage_area,
            'drainage_area_m2': area_m2,
            'runoff_coefficient': runoff_coefficient,
            'peak_discharge_m3_per_s': peak_discharge,
            'formula': 'Q = C * i * A'
        }
        
        print(f"✓ Пиковый расход рассчитан: {peak_discharge:.2f} м³/с")
        return self.hydrology_results['rational_method']
    
    def calculate_time_of_concentration(self, slope: float, length: float) -> Dict[str, any]:
        """
        Расчёт времени концентрации.
        
        Args:
            slope: Крутизна склона (проценты)
            length: Длина водосбора (м)
        
        Returns:
            Словарь с результатами расчёта
        """
        # Формула Kirpich
        tc_seconds = 0.0194 * (length ** 0.77) / (slope ** 0.385)
        tc_minutes = tc_seconds / 60
        tc_hours = tc_minutes / 60
        
        self.hydrology_results['time_of_concentration'] = {
            'slope_percent': slope,
            'length_m': length,
            'tc_seconds': tc_seconds,
            'tc_minutes': tc_minutes,
            'tc_hours': tc_hours,
            'formula': 'Kirpich: Tc = 0.0194 * L^0.77 / S^0.385'
        }
        
        print(f"✓ Время концентрации рассчитано: {tc_minutes:.2f} мин")
        return self.hydrology_results['time_of_concentration']
    
    def calculate_infiltration_rate(self) -> Dict[str, any]:
        """
        Расчёт скорости инфильтрации.
        
        Returns:
            Словарь с результатами расчёта
        """
        if self.soil_data is None:
            raise ValueError("Данные о почвах не загружены. Используйте load_soil_data()")
        
        # Типичные скорости инфильтрации по типам почв (мм/ч)
        infiltration_rates = {
            'sandy_loam': 25,
            'loam': 15,
            'clay_loam': 10,
            'silt_loam': 12,
            'clay': 5,
            'sandy': 35,
            'silt': 8
        }
        
        # Применение к данным о почвах
        soil_with_infiltration = self.soil_data.copy()
        soil_with_infiltration['infiltration_rate'] = soil_with_infiltration['soil_type'].map(infiltration_rates)
        
        mean_infiltration = soil_with_infiltration['infiltration_rate'].mean()
        
        self.hydrology_results['infiltration'] = {
            'infiltration_rates': infiltration_rates,
            'mean_infiltration_rate_mm_per_hour': float(mean_infiltration),
            'soil_with_infiltration': soil_with_infiltration
        }
        
        print(f"✓ Скорость инфильтрации рассчитана: {mean_infiltration:.1f} мм/ч")
        return self.hydrology_results['infiltration']
    
    def calculate_green_infrastructure_benefits(self, green_area: float, total_area: float) -> Dict[str, any]:
        """
        Расчёт benefits зелёной инфраструктуры.
        
        Args:
            green_area: Площадь зелёной инфраструктуры (м²)
            total_area: Общая площадь (м²)
        
        Returns:
            Словарь с результатами расчёта benefits
        """
        green_ratio = green_area / total_area
        
        # Оценочные benefits (приближённые значения)
        stormwater_reduction = green_ratio * 0.6  # 60% reduction
        heat_island_reduction = green_ratio * 0.3  # 30% reduction
        air_quality_improvement = green_ratio * 0.25  # 25% improvement
        
        self.hydrology_results['green_infrastructure_benefits'] = {
            'green_area_m2': green_area,
            'total_area_m2': total_area,
            'green_ratio': green_ratio,
            'stormwater_reduction_percent': stormwater_reduction * 100,
            'heat_island_reduction_percent': heat_island_reduction * 100,
            'air_quality_improvement_percent': air_quality_improvement * 100
        }
        
        print(f"✓ Benefits зелёной инфраструктуры рассчитаны")
        return self.hydrology_results['green_infrastructure_benefits']
    
    def get_all_results(self) -> Dict[str, any]:
        """Получение всех результатов гидрологического анализа."""
        return self.hydrology_results.copy()
    
    def save_results(self, output_path: str) -> None:
        """Сохранение результатов гидрологического анализа."""
        import json
        results = self.get_all_results()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Результаты гидрологического анализа сохранены в {output_path}")


if __name__ == "__main__":
    print("Hydrology Analyzer инициализирован")
    print("Используйте методы для гидрологического анализа:")
    print("  - load_dem('dem.tif')")
    print("  - load_land_use('lcu.shp')")
    print("  - load_soil_data('soil.shp')")
    print("  - calculate_runoff_coefficient()")
    print("  - calculate_rational_method(i, A)")
    print("  - calculate_time_of_concentration(slope, length)")
    print("  - calculate_infiltration_rate()")
    print("  - calculate_green_infrastructure_benefits(green_area, total_area)")
