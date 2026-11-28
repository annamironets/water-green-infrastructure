"""
Проектировщик общественных пространств
======================================

Модуль для проектирования общественных пространств водно-зелёной инфраструктуры.
"""

import numpy as np
import geopandas as gpd
from typing import Dict, List, Optional, Tuple
import os


class PublicSpaceDesigner:
    """
    Класс для проектирования общественных пространств.
    
    Функционал:
    - Проектирование парков и скверов
    - Создание водно-болотных угодий
    - Планирование пешеходных маршрутов
    - Оценка доступности
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация проектировщика общественных пространств.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.space_geometry = None
        self.space_results = {}
        
    def load_space_geometry(self, geometry_path: str) -> None:
        """
        Загрузка геометрии общественного пространства.
        
        Args:
            geometry_path: Путь к файлу геометрии (GeoJSON, Shapefile)
        """
        if geometry_path.endswith('.geojson'):
            self.space_geometry = gpd.read_file(geometry_path)
        else:
            self.space_geometry = gpd.read_file(geometry_path)
        print(f"✓ Загружена геометрия общественного пространства: {len(self.space_geometry)} пространств")
    
    def design_park(self, 
                    park_area: float,
                    park_type: str = 'urban_park',
                    green_ratio: float = 0.7,
                    water_ratio: float = 0.15,
                    built_ratio: float = 0.15) -> Dict[str, any]:
        """
        Проектирование парка.
        
        Args:
            park_area: Площадь парка (м²)
            park_type: Тип парка ('urban_park', 'linear_park', 'pocket_park')
            green_ratio: Доля зелёных насаждений (%)
            water_ratio: Доля водных объектов (%)
            built_ratio: Доля застроенных элементов (%)
        
        Returns:
            Словарь с результатами проектирования парка
        """
        # Распределение площадей
        green_area = park_area * green_ratio
        water_area = park_area * water_ratio
        built_area = park_area * built_ratio
        
        # Типы парков
        park_configs = {
            'urban_park': {
                'description': 'Городской парк',
                'recommended_amenities': ['playground', 'sports_field', 'cafeteria', 'parking'],
                'min_area_m2': 10000
            },
            'linear_park': {
                'description': 'Линейный парк',
                'recommended_amenities': ['walking_path', 'seating', 'lighting', 'planting'],
                'min_area_m2': 5000
            },
            'pocket_park': {
                'description': 'Парковая зона',
                'recommended_amenities': ['seating', 'planting', 'lighting'],
                'min_area_m2': 500
            }
        }
        
        park_config = park_configs.get(park_type, park_configs['urban_park'])
        
        self.space_results['park'] = {
            'park_area_m2': park_area,
            'park_type': park_type,
            'park_description': park_config['description'],
            'green_area_m2': green_area,
            'water_area_m2': water_area,
            'built_area_m2': built_area,
            'recommended_amenities': park_config['recommended_amenities'],
            'min_area_m2': park_config['min_area_m2']
        }
        
        print(f"✓ Парк спроектирован: {park_type}, площадь={park_area:.0f} м²")
        return self.space_results['park']
    
    def design_wetland(self, 
                       wetland_area: float,
                       wetland_type: str = 'constructed_wetland',
                       depth_m: float = 1.5) -> Dict[str, any]:
        """
        Проектирование водно-болотных угодий.
        
        Args:
            wetland_area: Площадь водно-болотных угодий (м²)
            wetland_type: Тип водно-болотных угодий ('constructed_wetland', 'natural_wetland', 'bioswale')
            depth_m: Глубина (м)
        
        Returns:
            Словарь с результатами проектирования водно-болотных угодий
        """
        wetland_configs = {
            'constructed_wetland': {
                'description': 'Конструируемые водно-болотные угодья',
                'stormwater_capacity_m3_per_ha': 5000,
                'pollution_removal_efficiency': 0.6,
                'recommended_plants': ['reed', 'cattail', 'iris', 'bulrush']
            },
            'natural_wetland': {
                'description': 'Естественные водно-болотные угодья',
                'stormwater_capacity_m3_per_ha': 8000,
                'pollution_removal_efficiency': 0.7,
                'recommended_plants': ['cattail', 'bulrush', 'marsh_grass', 'water_lily']
            },
            'bioswale': {
                'description': 'Биодренажные системы',
                'stormwater_capacity_m3_per_ha': 3000,
                'pollution_removal_efficiency': 0.5,
                'recommended_plants': ['sedum', 'lavender', 'yarrow', 'sage']
            }
        }
        
        wetland_config = wetland_configs.get(wetland_type, wetland_configs['constructed_wetland'])
        
        # Объём задерживаемой воды
        stormwater_capacity = wetland_area / 10000 * wetland_config['stormwater_capacity_m3_per_ha']
        
        self.space_results['wetland'] = {
            'wetland_area_m2': wetland_area,
            'wetland_type': wetland_type,
            'wetland_description': wetland_config['description'],
            'depth_m': depth_m,
            'stormwater_capacity_m3': stormwater_capacity,
            'pollution_removal_efficiency': wetland_config['pollution_removal_efficiency'],
            'recommended_plants': wetland_config['recommended_plants']
        }
        
        print(f"✓ Водно-болотные угодья спроектированы: {wetland_type}, объём={stormwater_capacity:.0f} м³")
        return self.space_results['wetland']
    
    def design_plaza(self, 
                     plaza_area: float,
                     plaza_type: str = 'pedestrian_plaza',
                     green_ratio: float = 0.3,
                     water_feature: bool = True) -> Dict[str, any]:
        """
        Проектирование пешеходной площади.
        
        Args:
            plaza_area: Площадь площади (м²)
            plaza_type: Тип площади ('pedestrian_plaza', 'squares', 'courtyard')
            green_ratio: Доля зелёных элементов (%)
            water_feature: Наличие водного элемента
        
        Returns:
            Словарь с результатами проектирования площади
        """
        green_area = plaza_area * green_ratio
        paved_area = plaza_area * (1 - green_ratio)
        
        plaza_configs = {
            'pedestrian_plaza': {
                'description': 'Пешеходная площадь',
                'recommended_amenities': ['seating', 'lighting', 'planting', 'fountain'],
                'max_pavement_ratio': 0.7
            },
            'squares': {
                'description': 'Площадь',
                'recommended_amenities': ['seating', 'lighting', 'planting', 'fountain', 'sculpture'],
                'max_pavement_ratio': 0.6
            },
            'courtyard': {
                'description': 'Двор',
                'recommended_amenities': ['seating', 'planting', 'water_feature'],
                'max_pavement_ratio': 0.5
            }
        }
        
        plaza_config = plaza_configs.get(plaza_type, plaza_configs['pedestrian_plaza'])
        
        self.space_results['plaza'] = {
            'plaza_area_m2': plaza_area,
            'plaza_type': plaza_type,
            'plaza_description': plaza_config['description'],
            'green_area_m2': green_area,
            'paved_area_m2': paved_area,
            'recommended_amenities': plaza_config['recommended_amenities'],
            'water_feature': water_feature,
            'max_pavement_ratio': plaza_config['max_pavement_ratio']
        }
        
        print(f"✓ Пешеходная площадь спроектирована: {plaza_type}, площадь={plaza_area:.0f} м²")
        return self.space_results['plaza']
    
    def design_walking_path(self, 
                            path_length: float,
                            path_width: float = 3.0,
                            surface_type: str = 'permeable_pavement',
                            green_corridor: bool = True) -> Dict[str, any]:
        """
        Проектирование пешеходного маршрута.
        
        Args:
            path_length: Длина маршрута (м)
            path_width: Ширина маршрута (м)
            surface_type: Тип покрытия ('permeable_pavement', 'concrete', 'asphalt')
            green_corridor: Наличие зелёного коридора
        
        Returns:
            Словарь с результатами проектирования маршрута
        """
        path_area = path_length * path_width
        
        surface_configs = {
            'permeable_pavement': {
                'description': 'Проницаемое покрытие',
                'stormwater_capacity_m3_per_m2': 0.05,
                'cooling_effect': 'high'
            },
            'concrete': {
                'description': 'Бетонное покрытие',
                'stormwater_capacity_m3_per_m2': 0.0,
                'cooling_effect': 'medium'
            },
            'asphalt': {
                'description': 'Асфальтовое покрытие',
                'stormwater_capacity_m3_per_m2': 0.0,
                'cooling_effect': 'low'
            }
        }
        
        surface_config = surface_configs.get(surface_type, surface_configs['permeable_pavement'])
        
        # Объём задерживаемой воды
        stormwater_capacity = path_area * surface_config['stormwater_capacity_m3_per_m2']
        
        self.space_results['walking_path'] = {
            'path_length_m': path_length,
            'path_width_m': path_width,
            'path_area_m2': path_area,
            'surface_type': surface_type,
            'surface_description': surface_config['description'],
            'stormwater_capacity_m3': stormwater_capacity,
            'cooling_effect': surface_config['cooling_effect'],
            'green_corridor': green_corridor
        }
        
        print(f"✓ Пешеходный маршрут спроектирован: длина={path_length:.0f} м")
        return self.space_results['walking_path']
    
    def get_all_results(self) -> Dict[str, any]:
        """Получение всех результатов проектирования общественных пространств."""
        return self.space_results.copy()
    
    def save_results(self, output_path: str) -> None:
        """Сохранение результатов проектирования общественных пространств."""
        import json
        results = self.get_all_results()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Результаты проектирования общественных пространств сохранены в {output_path}")


if __name__ == "__main__":
    print("Public Space Designer инициализирован")
    print("Используйте методы для проектирования общественных пространств:")
    print("  - load_space_geometry('space.geojson')")
    print("  - design_park(park_area, park_type, green_ratio, water_ratio, built_ratio)")
    print("  - design_wetland(wetland_area, wetland_type, depth_m)")
    print("  - design_plaza(plaza_area, plaza_type, green_ratio, water_feature)")
    print("  - design_walking_path(path_length, path_width, surface_type, green_corridor)")
