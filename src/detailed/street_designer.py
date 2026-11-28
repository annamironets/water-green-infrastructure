"""
Проектировщик улиц с озеленением
==================================

Модуль для проектирования улиц водно-зелёной инфраструктуры.
"""

import numpy as np
import geopandas as gpd
from typing import Dict, List, Optional, Tuple
import os


class StreetDesigner:
    """
    Класс для проектирования улиц с озеленением.
    
    Функционал:
    - Проектирование тротуаров и проезжей части
    - Планирование уличного озеленения
    - Проектирование дождевых садов
    - Оценка затенения и охлаждения
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация проектировщика улиц.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.street_geometry = None
        self.tree_planning = None
        self.street_results = {}
        
    def load_street_geometry(self, geometry_path: str) -> None:
        """
        Загрузка геометрии улицы.
        
        Args:
            geometry_path: Путь к файлу геометрии (GeoJSON, Shapefile)
        """
        if geometry_path.endswith('.geojson'):
            self.street_geometry = gpd.read_file(geometry_path)
        else:
            self.street_geometry = gpd.read_file(geometry_path)
        print(f"✓ Загружена геометрия улицы: {len(self.street_geometry)} улиц")
    
    def design_street_cross_section(self, 
                                     street_width: float,
                                     sidewalk_width: float = 3.0,
                                     planting_zone_width: float = 2.0,
                                     bike_lane_width: float = 1.5,
                                     parking_width: float = 3.0) -> Dict[str, any]:
        """
        Проектирование поперечного сечения улицы.
        
        Args:
            street_width: Общая ширина улицы (м)
            sidewalk_width: Ширина тротуара (м)
            planting_zone_width: Ширина посадочной зоны (м)
            bike_lane_width: Ширина велодорожки (м)
            parking_width: Ширина парковочной полосы (м)
        
        Returns:
            Словарь с результатами проектирования поперечного сечения
        """
        # Проверка ширины
        total_width = (sidewalk_width * 2) + planting_zone_width * 2 + bike_lane_width * 2 + parking_width * 2
        
        if total_width > street_width:
            print(f"⚠ Ширина элементов ({total_width:.1f} м) превышает ширину улицы ({street_width:.1f} м)")
        
        cross_section = {
            'street_width_m': street_width,
            'sidewalk_width_m': sidewalk_width,
            'planting_zone_width_m': planting_zone_width,
            'bike_lane_width_m': bike_lane_width,
            'parking_width_m': parking_width,
            'total_elements_width_m': total_width,
            'configuration': 'two_sided' if total_width <= street_width else 'one_sided'
        }
        
        self.street_results['cross_section'] = cross_section
        
        print(f"✓ Поперечное сечение улицы спроектировано")
        return cross_section
    
    def plan_street_trees(self, 
                          street_length: float,
                          tree_spacing: float = 6.0,
                          tree_species: str = 'Platanus × acerifolia',
                          planting_side: str = 'both') -> Dict[str, any]:
        """
        Планирование уличных деревьев.
        
        Args:
            street_length: Длина улицы (м)
            tree_spacing: Расстояние между деревьями (м)
            tree_species: Вид дерева
            planting_side: Стороны посадки ('both', 'left', 'right')
        
        Returns:
            Словарь с результатами планирования деревьев
        """
        # Количество деревьев
        trees_per_side = int(street_length / tree_spacing) + 1
        total_trees = trees_per_side * 2 if planting_side == 'both' else trees_per_side
        
        # Характеристики дерева
        tree_specs = {
            'Platanus × acerifolia': {
                'common_name': 'Липа городская',
                'max_height_m': 25,
                'crown_spread_m': 15,
                'root_depth_m': 3,
                'drought_tolerance': 'high'
            },
            'Acer platanoides': {
                'common_name': 'Клен платанолистный',
                'max_height_m': 20,
                'crown_spread_m': 12,
                'root_depth_m': 2.5,
                'drought_tolerance': 'medium'
            },
            'Tilia × europaea': {
                'common_name': 'Липа мелколистная',
                'max_height_m': 25,
                'crown_spread_m': 15,
                'root_depth_m': 3,
                'drought_tolerance': 'medium'
            }
        }
        
        species_data = tree_specs.get(tree_species, tree_specs['Platanus × acerifolia'])
        
        # Площадь покрытия кроной
        crown_radius = species_data['crown_spread_m'] / 2
        crown_area = np.pi * crown_radius ** 2
        total_crown_area = total_trees * crown_area
        
        self.street_results['street_trees'] = {
            'street_length_m': street_length,
            'tree_spacing_m': tree_spacing,
            'tree_species': tree_species,
            'species_common_name': species_data['common_name'],
            'trees_per_side': trees_per_side,
            'total_trees': total_trees,
            'crown_radius_m': crown_radius,
            'crown_area_m2': crown_area,
            'total_crown_area_m2': total_crown_area,
            'planting_side': planting_side,
            'max_height_m': species_data['max_height_m'],
            'root_depth_m': species_data['root_depth_m'],
            'drought_tolerance': species_data['drought_tolerance']
        }
        
        print(f"✓ Уличные деревья спланированы: {total_trees} деревьев")
        return self.street_results['street_trees']
    
    def design_rain_gardens(self, 
                            street_length: float,
                            garden_width: float = 1.5,
                            garden_spacing: float = 10.0) -> Dict[str, any]:
        """
        Проектирование дождевых садов.
        
        Args:
            street_length: Длина улицы (м)
            garden_width: Ширина дождевого сада (м)
            garden_spacing: Расстояние между садами (м)
        
        Returns:
            Словарь с результатами проектирования дождевых садов
        """
        # Количество садов
        num_gardens = int(street_length / garden_spacing)
        
        # Площадь каждого сада
        garden_area = garden_width * garden_spacing
        
        # Общая площадь
        total_garden_area = num_gardens * garden_area
        
        # Объём задерживаемой воды (приблизительно 30 см глубина)
        water_retention_volume = total_garden_area * 0.3
        
        self.street_results['rain_gardens'] = {
            'street_length_m': street_length,
            'garden_width_m': garden_width,
            'garden_spacing_m': garden_spacing,
            'num_gardens': num_gardens,
            'garden_area_m2': garden_area,
            'total_garden_area_m2': total_garden_area,
            'water_retention_volume_m3': water_retention_volume,
            'stormwater_capacity_liters': water_retention_volume * 1000
        }
        
        print(f"✓ Дождевые сады спроектированы: {num_gardens} садов")
        return self.street_results['rain_gardens']
    
    def design_bioswale(self, 
                        street_length: float,
                        bioswale_width: float = 2.0,
                        infiltration_rate: float = 0.0001) -> Dict[str, any]:
        """
        Проектирование биодренажной системы (bioswale).
        
        Args:
            street_length: Длина улицы (м)
            bioswale_width: Ширина биодренажа (м)
            infiltration_rate: Коэффициент инфильтрации (1/с)
        
        Returns:
            Словарь с результатами проектирования биодренажа
        """
        # Площадь биодренажа
        bioswale_area = street_length * bioswale_width
        
        # Объём задерживаемой воды
        water_retention_volume = bioswale_area * 0.3  # 30 см глубина
        
        # Скорость инфильтрации
        infiltration_rate_per_hour = infiltration_rate * 3600
        
        self.street_results['bioswale'] = {
            'street_length_m': street_length,
            'bioswale_width_m': bioswale_width,
            'bioswale_area_m2': bioswale_area,
            'water_retention_volume_m3': water_retention_volume,
            'infiltration_rate_per_hour': infiltration_rate_per_hour,
            'stormwater_capacity_liters': water_retention_volume * 1000
        }
        
        print(f"✓ Биодренаж спроектирован: {bioswale_area:.1f} м²")
        return self.street_results['bioswale']
    
    def calculate_shade_coverage(self, 
                                  tree_data: Dict,
                                  street_width: float) -> Dict[str, any]:
        """
        Расчёт покрытия тени.
        
        Args:
            tree_data: Данные о деревьях
            street_width: Ширина улицы (м)
        
        Returns:
            Словарь с результатами расчёта покрытия тени
        """
        crown_radius = tree_data.get('crown_radius_m', 3.0)
        street_area = street_width * 10  # упрощённая длина
        
        # Площадь кроны
        crown_area = np.pi * crown_radius ** 2
        
        # Покрытие тени (упрощённо)
        shade_coverage = min(1.0, crown_area / (street_width * 10))
        
        self.street_results['shade_coverage'] = {
            'crown_radius_m': crown_radius,
            'street_width_m': street_width,
            'crown_area_m2': crown_area,
            'shade_coverage_percent': shade_coverage * 100
        }
        
        print(f"✓ Покрытие тени рассчитано: {shade_coverage*100:.0f}%")
        return self.street_results['shade_coverage']
    
    def get_all_results(self) -> Dict[str, any]:
        """Получение всех результатов проектирования улиц."""
        return self.street_results.copy()
    
    def save_results(self, output_path: str) -> None:
        """Сохранение результатов проектирования улиц."""
        import json
        results = self.get_all_results()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Результаты проектирования улиц сохранены в {output_path}")


if __name__ == "__main__":
    print("Street Designer инициализирован")
    print("Используйте методы для проектирования улиц:")
    print("  - load_street_geometry('street.geojson')")
    print("  - design_street_cross_section(street_width, sidewalk_width, planting_zone_width, bike_lane_width, parking_width)")
    print("  - plan_street_trees(street_length, tree_spacing, tree_species, planting_side)")
    print("  - design_rain_gardens(street_length, garden_width, garden_spacing)")
    print("  - design_bioswale(street_length, bioswale_width, infiltration_rate)")
    print("  - calculate_shade_coverage(tree_data, street_width)")
