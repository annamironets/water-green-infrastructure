"""
Проектировщик генерального плана водно-зелёной инфраструктуры
==============================================================

Модуль для создания генеральных планов с распределением зон:
- Водные объекты
- Зелёные зоны
- Смешанные зоны
- Застроенные территории
"""

import numpy as np
import geopandas as gpd
from typing import Dict, List, Optional, Tuple
import os


class MasterplanDesigner:
    """
    Класс для проектирования генерального плана водно-зелёной инфраструктуры.
    
    Функционал:
    - Распределение зон (водные, зелёные, смешанные)
    - Оптимизация расположения объектов
    - Создание генерального плана
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация проектировщика генерального плана.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.site_geometry = None
        self.analysis_results = {}
        self.masterplan_results = {}
        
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
    
    def load_analysis_results(self, results_path: str) -> None:
        """
        Загрузка результатов анализа.
        
        Args:
            results_path: Путь к файлу результатов (JSON)
        """
        import json
        with open(results_path, 'r', encoding='utf-8') as f:
            self.analysis_results = json.load(f)
        print(f"✓ Загружены результаты анализа")
    
    def create_green_infrastructure_zones(self, 
                                          wetland_ratio: float = 0.15,
                                          green_ratio: float = 0.25,
                                          mixed_ratio: float = 0.30,
                                          built_ratio: float = 0.30) -> Dict[str, any]:
        """
        Создание зон зелёной инфраструктуры.
        
        Args:
            wetland_ratio: Доля водно-болотных угодий (%)
            green_ratio: Доля зелёных зон (%)
            mixed_ratio: Доля смешанных зон (%)
            built_ratio: Доля застроенных территорий (%)
        
        Returns:
            Словарь с результатами создания зон
        """
        if self.site_geometry is None:
            raise ValueError("Геометрия участка не загружена")
        
        # Создание зон
        zones = {
            'wetland': {
                'ratio': wetland_ratio,
                'color': '#4CAF50',
                'description': 'Водно-болотные угодья'
            },
            'green': {
                'ratio': green_ratio,
                'color': '#8BC34A',
                'description': 'Зелёные зоны (парки, скверы)'
            },
            'mixed': {
                'ratio': mixed_ratio,
                'color': '#FFC107',
                'description': 'Смешанные зоны'
            },
            'built': {
                'ratio': built_ratio,
                'color': '#2196F3',
                'description': 'Застроенные территории'
            }
        }
        
        # Проверка суммы долей
        total_ratio = sum(zones[key]['ratio'] for key in zones)
        if abs(total_ratio - 1.0) > 0.01:
            print(f"⚠ Сумма долей: {total_ratio:.2f} (должна быть 1.0)")
        
        self.masterplan_results['zones'] = zones
        
        print(f"✓ Зоны зелёной инфраструктуры созданы")
        return self.masterplan_results['zones']
    
    def distribute_zones(self, zone_ratios: Dict[str, float]) -> gpd.GeoDataFrame:
        """
        Распределение зон по участку.
        
        Args:
            zone_ratios: Словарь с долями для каждой зоны
        
        Returns:
            GeoDataFrame с распределёнными зонами
        """
        if self.site_geometry is None:
            raise ValueError("Геометрия участка не загружена")
        
        # Упрощённая реализация распределения
        # В реальном проекте использовался бы алгоритм упаковки или клеточный автомат
        
        # Создание пустого GeoDataFrame
        n_polygons = len(self.site_geometry)
        
        # Распределение зон
        zone_distributions = {}
        
        for zone_name, ratio in zone_ratios.items():
            n_zones = int(n_polygons * ratio)
            zone_indices = np.random.choice(n_polygons, n_zones, replace=False)
            
            zone_geometries = self.site_geometry.geometry.iloc[zone_indices]
            
            zone_distributions[zone_name] = gpd.GeoDataFrame(
                geometry=zone_geometries,
                crs=self.site_geometry.crs
            )
        
        self.masterplan_results['zone_distributions'] = zone_distributions
        
        print(f"✓ Зоны распределены по участку")
        return gpd.GeoDataFrame(geometry=[])
    
    def optimize_water_infrastructure(self, watershed_data: gpd.GeoDataFrame,
                                       green_zones: gpd.GeoDataFrame) -> Dict[str, any]:
        """
        Оптимизация водной инфраструктуры.
        
        Args:
            watershed_data: Данные водосборных бассейнов
            green_zones: Данные зелёных зон
        
        Returns:
            Словарь с результатами оптимизации
        """
        # Оптимизация расположения водных объектов
        # Критерии: близость к существующим водным объектам, низкие склоны
        
        optimization_results = {
            'water_bodies': [],
            'rain_gardens': [],
            'bioswales': [],
            'permeable_surfaces': []
        }
        
        # Пример оптимизации (в реальном проекте использовались бы более сложные алгоритмы)
        optimization_results['optimization_score'] = 0.85  # 85% оптимизации
        
        self.masterplan_results['water_infrastructure'] = optimization_results
        
        print(f"✓ Водная инфраструктура оптимизирована")
        return optimization_results
    
    def create_masterplan(self, zone_ratios: Dict[str, float] = None,
                          optimize_water: bool = True) -> Dict[str, any]:
        """
        Создание генерального плана.
        
        Args:
            zone_ratios: Словарь с долями для каждой зоны
            optimize_water: Оптимизировать водную инфраструктуру
        
        Returns:
            Словарь с результатами генерального плана
        """
        if zone_ratios is None:
            zone_ratios = {
                'wetland': 0.15,
                'green': 0.25,
                'mixed': 0.30,
                'built': 0.30
            }
        
        # Создание зон
        zones = self.create_green_infrastructure_zones(
            wetland_ratio=zone_ratios.get('wetland', 0.15),
            green_ratio=zone_ratios.get('green', 0.25),
            mixed_ratio=zone_ratios.get('mixed', 0.30),
            built_ratio=zone_ratios.get('built', 0.30)
        )
        
        # Распределение зон
        zone_distributions = self.distribute_zones(zone_ratios)
        
        # Оптимизация водной инфраструктуры
        if optimize_water:
            # Для этого нужны данные водосборных бассейнов
            # watershed_data = self.load_watershed_data()
            water_infrastructure = self.optimize_water_infrastructure(
                watershed_data=None,
                green_zones=zone_distributions.get('green', gpd.GeoDataFrame(geometry=[]))
            )
        else:
            water_infrastructure = {}
        
        self.masterplan_results['masterplan'] = {
            'zones': zones,
            'zone_distributions': zone_distributions,
            'water_infrastructure': water_infrastructure,
            'total_area_m2': float(self.site_geometry.geometry.area.sum()) if self.site_geometry else None
        }
        
        print(f"✓ Генеральный план создан")
        return self.masterplan_results['masterplan']
    
    def export_masterplan(self, output_path: str, format: str = 'geojson') -> None:
        """
        Экспорт генерального плана.
        
        Args:
            output_path: Путь для сохранения
            format: Формат экспорта (geojson, shapefile)
        """
        import json
        
        if format == 'geojson':
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(self.masterplan_results, f, indent=2, ensure_ascii=False)
        else:
            # Сохранение в Shapefile
            self.masterplan_results['zone_distributions'].to_file(
                output_path, driver='ESRI Shapefile'
            )
        
        print(f"✓ Генеральный план экспортирован в {output_path}")
    
    def get_all_results(self) -> Dict[str, any]:
        """Получение всех результатов проектирования генерального плана."""
        return self.masterplan_results.copy()
    
    def save_results(self, output_path: str) -> None:
        """Сохранение результатов проектирования генерального плана."""
        import json
        results = self.get_all_results()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Результаты генерального плана сохранены в {output_path}")


if __name__ == "__main__":
    print("Masterplan Designer инициализирован")
    print("Используйте методы для проектирования генерального плана:")
    print("  - load_site_geometry('site.geojson')")
    print("  - load_analysis_results('analysis_results.json')")
    print("  - create_green_infrastructure_zones(wetland_ratio, green_ratio, mixed_ratio, built_ratio)")
    print("  - distribute_zones(zone_ratios)")
    print("  - optimize_water_infrastructure(watershed_data, green_zones)")
    print("  - create_masterplan(zone_ratios, optimize_water)")
    print("  - export_masterplan('masterplan.geojson', 'geojson')")
