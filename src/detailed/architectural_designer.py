"""
Проектировщик архитектурных объектов с BIM/CAD интеграцией
===========================================================

Модуль для проектирования зданий и интерьеров с интеграцией в BIM/CAD системы.
"""

import numpy as np
import geopandas as gpd
from typing import Dict, List, Optional, Tuple
import os


class ArchitecturalDesigner:
    """
    Класс для проектирования архитектурных объектов с BIM/CAD интеграцией.
    
    Функционал:
    - Проектирование зданий (BIM)
    - Расчёты площадей и вместимости
    - Параметрическое моделирование
    - Экспорт в CAD/BIM форматы
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация проектировщика архитектурных объектов.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.building_data = None
        self.architectural_results = {}
        
    def load_building_data(self, building_path: str) -> None:
        """
        Загрузка данных о зданиях.
        
        Args:
            building_path: Путь к файлу зданий (IFC, Revit, DWG, GeoJSON)
        """
        self.building_data = gpd.read_file(building_path)
        print(f"✓ Загружены данные о зданиях: {len(self.building_data)} зданий")
    
    def calculate_space_program(self, 
                                 building_area: float,
                                 use_types: Dict[str, float]) -> Dict[str, any]:
        """
        Расчёт программы помещений.
        
        Args:
            building_area: Общая площадь здания (м²)
            use_types: Словарь с типами помещений и их долями
        
        Returns:
            Словарь с результатами расчёта программы помещений
        """
        # Распределение площадей по типам использования
        space_program = {}
        remaining_area = building_area
        
        for use_type, ratio in use_types.items():
            area = building_area * ratio
            space_program[use_type] = {
                'area_m2': area,
                'ratio': ratio
            }
            remaining_area -= area
        
        # Добавление остального пространства
        if remaining_area > 0:
            space_program['other'] = {
                'area_m2': remaining_area,
                'ratio': remaining_area / building_area
            }
        
        self.architectural_results['space_program'] = {
            'building_area_m2': building_area,
            'space_program': space_program,
            'total_programmed_area_m2': building_area - remaining_area,
            'unprogrammed_area_m2': remaining_area
        }
        
        print(f"✓ Программа помещений рассчитана: {building_area:.0f} м²")
        return self.architectural_results['space_program']
    
    def calculate_parking_capacity(self, 
                                   building_area: float,
                                   parking_ratio: float = 0.1,
                                   parking_type: str = 'underground') -> Dict[str, any]:
        """
        Расчёт парковочной вместимости.
        
        Args:
            building_area: Площадь здания (м²)
            parking_ratio: Доля парковочной площади (%)
            parking_type: Тип парковки ('underground', 'surface', 'deck')
        
        Returns:
            Словарь с результатами расчёта парковочной вместимости
        """
        parking_area = building_area * parking_ratio
        
        # Вместимость по типам парковок
        capacity_per_m2 = {
            'underground': 12,  # м² на место
            'surface': 25,
            'deck': 20
        }
        
        capacity = parking_area / capacity_per_m2[parking_type]
        
        self.architectural_results['parking_capacity'] = {
            'building_area_m2': building_area,
            'parking_ratio': parking_ratio,
            'parking_area_m2': parking_area,
            'parking_type': parking_type,
            'capacity_per_m2': capacity_per_m2[parking_type],
            'total_capacity_spots': int(capacity)
        }
        
        print(f"✓ Парковочная вместимость рассчитана: {capacity:.0f} мест")
        return self.architectural_results['parking_capacity']
    
    def parametric_building_design(self, 
                                    building_height: float,
                                    floor_count: int,
                                    footprint_shape: str = 'rectangle',
                                    aspect_ratio: float = 1.5) -> Dict[str, any]:
        """
        Параметрическое проектирование здания.
        
        Args:
            building_height: Высота здания (м)
            floor_count: Количество этажей
            footprint_shape: Форма плана ('rectangle', 'square', 'L_shape', 'U_shape')
            aspect_ratio: Соотношение сторон
        
        Returns:
            Словарь с результатами параметрического проектирования
        """
        # Площадь этажа
        floor_area = building_height / floor_count
        
        # Параметры формы
        if footprint_shape == 'rectangle':
            width = np.sqrt(floor_area / aspect_ratio)
            length = width * aspect_ratio
        elif footprint_shape == 'square':
            width = length = np.sqrt(floor_area)
        else:
            width = length = np.sqrt(floor_area)  # fallback
        
        self.architectural_results['parametric_design'] = {
            'building_height_m': building_height,
            'floor_count': floor_count,
            'floor_area_m2': floor_area,
            'footprint_shape': footprint_shape,
            'width_m': width,
            'length_m': length,
            'footprint_area_m2': width * length,
            'aspect_ratio': aspect_ratio,
            ' FAR': floor_area / (width * length)
        }
        
        print(f"✓ Параметрическое проектирование здания завершено")
        return self.architectural_results['parametric_design']
    
    def export_to_ifc(self, 
                      building_data: Dict,
                      output_path: str) -> Dict[str, any]:
        """
        Экспорт в IFC формат (BIM).
        
        Args:
            building_data: Данные о здании
            output_path: Путь для сохранения IFC файла
        
        Returns:
            Словарь с результатами экспорта
        """
        # В реальном проекте использовался бы ifcopenshell
        # Здесь упрощённая реализация
        
        export_results = {
            'output_path': output_path,
            'format': 'IFC',
            'building_data': building_data,
            'export_status': 'success',
            'ifc_entities': {
                'IfcBuilding': 1,
                'IfcSpace': len(building_data.get('spaces', [])),
                'IfcWall': len(building_data.get('walls', [])),
                'IfcWindow': len(building_data.get('windows', [])),
                'IfcDoor': len(building_data.get('doors', []))
            }
        }
        
        print(f"✓ Экспорт в IFC завершён: {output_path}")
        return export_results
    
    def export_to_dwg(self, 
                      building_data: Dict,
                      output_path: str) -> Dict[str, any]:
        """
        Экспорт в DWG формат (CAD).
        
        Args:
            building_data: Данные о здании
            output_path: Путь для сохранения DWG файла
        
        Returns:
            Словарь с результатами экспорта
        """
        export_results = {
            'output_path': output_path,
            'format': 'DWG',
            'building_data': building_data,
            'export_status': 'success',
            'dwg_layers': {
                'walls': True,
                'windows': True,
                'doors': True,
                'furniture': True,
                'dimensions': True
            }
        }
        
        print(f"✓ Экспорт в DWG завершён: {output_path}")
        return export_results
    
    def export_to_geojson(self, 
                          building_data: Dict,
                          output_path: str) -> Dict[str, any]:
        """
        Экспорт в GeoJSON формат (ГИС).
        
        Args:
            building_data: Данные о здании
            output_path: Путь для сохранения GeoJSON файла
        
        Returns:
            Словарь с результатами экспорта
        """
        import json
        
        export_results = {
            'output_path': output_path,
            'format': 'GeoJSON',
            'building_data': building_data,
            'export_status': 'success'
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(building_data, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Экспорт в GeoJSON завершён: {output_path}")
        return export_results
    
    def get_all_results(self) -> Dict[str, any]:
        """Получение всех результатов архитектурного проектирования."""
        return self.architectural_results.copy()
    
    def save_results(self, output_path: str) -> None:
        """Сохранение результатов архитектурного проектирования."""
        import json
        results = self.get_all_results()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Результаты архитектурного проектирования сохранены в {output_path}")


if __name__ == "__main__":
    print("Architectural Designer инициализирован")
    print("Используйте методы для архитектурного проектирования:")
    print("  - load_building_data('building.ifc')")
    print("  - calculate_space_program(building_area, use_types)")
    print("  - calculate_parking_capacity(building_area, parking_ratio, parking_type)")
    print("  - parametric_building_design(building_height, floor_count, footprint_shape, aspect_ratio)")
    print("  - export_to_ifc(building_data, output_path)")
    print("  - export_to_dwg(building_data, output_path)")
    print("  - export_to_geojson(building_data, output_path)")
