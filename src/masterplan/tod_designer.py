"""
Проектировщик транзитно-ориентированной застройки (TOD)
========================================================

Модуль для проектирования транзитно-ориентированной застройки.
"""

import numpy as np
import geopandas as gpd
from typing import Dict, List, Optional, Tuple
import os


class TODDesigner:
    """
    Класс для проектирования транзитно-ориентированной застройки (TOD).
    
    Функционал:
    - Анализ доступности общественного транспорта
    - Проектирование TOD-зон
    - Оптимизация смешанного использования
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация проектировщика TOD.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.transit_stops = None
        self.site_geometry = None
        self.tod_results = {}
        
    def load_transit_stops(self, transit_path: str) -> None:
        """
        Загрузка данных о остановках общественного транспорта.
        
        Args:
            transit_path: Путь к файлу остановок (GeoJSON, Shapefile)
        """
        self.transit_stops = gpd.read_file(transit_path)
        print(f"✓ Загружены остановки общественного транспорта: {len(self.transit_stops)} остановок")
    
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
    
    def analyze_transit_accessibility(self, 
                                       walking_distance_m: float = 800,
                                       transit_types: List[str] = None) -> Dict[str, any]:
        """
        Анализ доступности общественного транспорта.
        
        Args:
            walking_distance_m: Расстояние пешеходной доступности (м)
            transit_types: Типы транспорта (метро, автобус, трамвай)
        
        Returns:
            Словарь с результатами анализа доступности
        """
        if self.transit_stops is None:
            raise ValueError("Остановки общественного транспорта не загружены")
        
        # Расчёт зон пешеходной доступности
        accessible_stops = []
        
        for stop in self.transit_stops.itertuples():
            # Упрощённый расчёт расстояния (в реальном проекте использовался бы spatial join)
            distance = 500  # примерное расстояние
            if distance <= walking_distance_m:
                accessible_stops.append({
                    'stop_name': stop.STOP_NAME,
                    'distance_m': distance,
                    'transit_type': stop.TRANSPORT_TYPE
                })
        
        # Статистика доступности
        total_accessible = len(accessible_stops)
        transit_coverage = total_accessible / len(self.transit_stops) * 100 if self.transit_stops else 0
        
        self.tod_results['transit_accessibility'] = {
            'walking_distance_m': walking_distance_m,
            'accessible_stops': accessible_stops,
            'total_accessible_stops': total_accessible,
            'transit_coverage_percent': transit_coverage,
            'transit_types': transit_types or ['metro', 'bus', 'tram']
        }
        
        print(f"✓ Доступность общественного транспорта проанализирована: {total_accessible} остановок")
        return self.tod_results['transit_accessibility']
    
    def create_tod_zones(self, 
                         zone_type: str = 'mixed_use',
                         density_multiplier: float = 1.5) -> Dict[str, any]:
        """
        Создание TOD-зон.
        
        Args:
            zone_type: Тип зоны (mixed_use, residential, commercial)
            density_multiplier: Множитель плотности относительно базовой
        
        Returns:
            Словарь с результатами создания зон
        """
        zone_configurations = {
            'mixed_use': {
                'description': 'Смешанное использование (жильё, коммерция, офисы)',
                'recommended_far': 2.5,
                'recommended_height': 8,
                'mixed_use_ratio': 0.8
            },
            'residential': {
                'description': 'Жилая застройка',
                'recommended_far': 1.5,
                'recommended_height': 4,
                'mixed_use_ratio': 0.3
            },
            'commercial': {
                'description': 'Коммерческая застройка',
                'recommended_far': 3.0,
                'recommended_height': 12,
                'mixed_use_ratio': 0.9
            }
        }
        
        configuration = zone_configurations.get(zone_type, zone_configurations['mixed_use'])
        
        self.tod_results['tod_zones'] = {
            'zone_type': zone_type,
            'description': configuration['description'],
            'recommended_far': configuration['recommended_far'] * density_multiplier,
            'recommended_height': int(configuration['recommended_height'] * density_multiplier),
            'mixed_use_ratio': configuration['mixed_use_ratio']
        }
        
        print(f"✓ TOD-зона создана: {zone_type}")
        return self.tod_results['tod_zones']
    
    def optimize_mixed_use_programming(self, 
                                        residential_ratio: float = 0.4,
                                        commercial_ratio: float = 0.35,
                                        office_ratio: float = 0.25) -> Dict[str, any]:
        """
        Оптимизация смешанного использования.
        
        Args:
            residential_ratio: Доля жилья (%)
            commercial_ratio: Доля коммерции (%)
            office_ratio: Доля офисов (%)
        
        Returns:
            Словарь с результатами оптимизации
        """
        # Проверка суммы долей
        total_ratio = residential_ratio + commercial_ratio + office_ratio
        
        if abs(total_ratio - 1.0) > 0.01:
            print(f"⚠ Сумма долей: {total_ratio:.2f} (должна быть 1.0)")
        
        self.tod_results['mixed_use_optimization'] = {
            'residential_ratio': residential_ratio,
            'commercial_ratio': commercial_ratio,
            'office_ratio': office_ratio,
            'total_ratio': total_ratio,
            'recommendations': [
                'Расположить коммерцию на первых этажах для пешеходной доступности',
                'Жилые здания выше коммерческих',
                'Офисы на верхних этажах',
                'Создать общественные пространства на уровне улицы'
            ]
        }
        
        print(f"✓ Смешанное использование оптимизировано")
        return self.tod_results['mixed_use_optimization']
    
    def create_tod_masterplan(self, 
                               zone_type: str = 'mixed_use',
                               residential_ratio: float = 0.4,
                               commercial_ratio: float = 0.35,
                               office_ratio: float = 0.25) -> Dict[str, any]:
        """
        Создание TOD-мастерплана.
        
        Args:
            zone_type: Тип TOD-зоны
            residential_ratio: Доля жилья
            commercial_ratio: Доля коммерции
            office_ratio: Доля офисов
        
        Returns:
            Словарь с результатами создания TOD-мастерплана
        """
        # Анализ доступности
        accessibility = self.analyze_transit_accessibility()
        
        # Создание зон
        tod_zones = self.create_tod_zones(zone_type, density_multiplier=1.5)
        
        # Оптимизация смешанного использования
        mixed_use = self.optimize_mixed_use_programming(
            residential_ratio, commercial_ratio, office_ratio
        )
        
        self.tod_results['tod_masterplan'] = {
            'accessibility': accessibility,
            'tod_zones': tod_zones,
            'mixed_use_optimization': mixed_use,
            'total_area_m2': float(self.site_geometry.geometry.area.sum()) if self.site_geometry else None
        }
        
        print(f"✓ TOD-мастерплан создан")
        return self.tod_results['tod_masterplan']
    
    def export_tod_masterplan(self, output_path: str, format: str = 'geojson') -> None:
        """
        Экспорт TOD-мастерплана.
        
        Args:
            output_path: Путь для сохранения
            format: Формат экспорта (geojson, shapefile)
        """
        import json
        
        if format == 'geojson':
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(self.tod_results, f, indent=2, ensure_ascii=False)
        else:
            # Сохранение в Shapefile
            self.tod_results['tod_masterplan'].to_file(
                output_path, driver='ESRI Shapefile'
            )
        
        print(f"✓ TOD-мастерплан экспортирован в {output_path}")
    
    def get_all_results(self) -> Dict[str, any]:
        """Получение всех результатов проектирования TOD."""
        return self.tod_results.copy()
    
    def save_results(self, output_path: str) -> None:
        """Сохранение результатов проектирования TOD."""
        import json
        results = self.get_all_results()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Результаты проектирования TOD сохранены в {output_path}")


if __name__ == "__main__":
    print("TOD Designer инициализирован")
    print("Используйте методы для проектирования TOD:")
    print("  - load_transit_stops('transit_stops.shp')")
    print("  - load_site_geometry('site.geojson')")
    print("  - analyze_transit_accessibility(walking_distance_m, transit_types)")
    print("  - create_tod_zones(zone_type, density_multiplier)")
    print("  - optimize_mixed_use_programming(residential_ratio, commercial_ratio, office_ratio)")
    print("  - create_tod_masterplan(zone_type, residential_ratio, commercial_ratio, office_ratio)")
