"""
Урбанистический калькулятор
============================

Модуль для расчётов в урбанистике (FAR, плотность, доступность).
"""

import numpy as np
from typing import Dict, List, Optional, Tuple


class UrbanCalculator:
    """
    Класс для урбанистических расчётов.
    
    Функционал:
    - Расчёт FAR (Floor Area Ratio)
    - Расчёт плотности населения
    - Расчёт доступности инфраструктуры
    - Расчёт парковочных норм
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация урбанистического калькулятора.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.urban_results = {}
        
    def calculate_far(self, 
                      total_floor_area: float,
                      site_area: float) -> Dict[str, any]:
        """
        Расчёт коэффициента этажности (FAR - Floor Area Ratio).
        
        Args:
            total_floor_area: Общая площадь этажей (м²)
            site_area: Площадь участка (м²)
        
        Returns:
            Словарь с результатами расчёта FAR
        """
        far = total_floor_area / site_area
        
        # Классификация FAR
        if far < 1.0:
            far_category = 'Low Density'
        elif far < 2.0:
            far_category = 'Medium Density'
        elif far < 3.0:
            far_category = 'High Density'
        else:
            far_category = 'Very High Density'
        
        self.urban_results['far'] = {
            'total_floor_area_m2': total_floor_area,
            'site_area_m2': site_area,
            'far': far,
            'far_category': far_category,
            'formula': 'FAR = Total Floor Area / Site Area'
        }
        
        print(f"✓ FAR рассчитан: {far:.2f} ({far_category})")
        return self.urban_results['far']
    
    def calculate_population_density(self, 
                                     population: int,
                                     area_m2: float) -> Dict[str, any]:
        """
        Расчёт плотности населения.
        
        Args:
            population: Численность населения
            area_m2: Площадь (м²)
        
        Returns:
            Словарь с результатами расчёта плотности населения
        """
        area_ha = area_m2 / 10000
        density_per_ha = population / area_ha
        density_per_km2 = population / (area_m2 / 1000000)
        
        # Классификация плотности
        if density_per_ha < 500:
            density_category = 'Low Density'
        elif density_per_ha < 2000:
            density_category = 'Medium Density'
        elif density_per_ha < 5000:
            density_category = 'High Density'
        else:
            density_category = 'Very High Density'
        
        self.urban_results['population_density'] = {
            'population': population,
            'area_m2': area_m2,
            'area_ha': area_ha,
            'density_per_ha': density_per_ha,
            'density_per_km2': density_per_km2,
            'density_category': density_category
        }
        
        print(f"✓ Плотность населения: {density_per_ha:.0f} чел/га ({density_category})")
        return self.urban_results['population_density']
    
    def calculate_parking_requirements(self, 
                                       building_area: float,
                                       use_type: str = 'mixed_use',
                                       parking_ratio: float = 0.1) -> Dict[str, any]:
        """
        Расчёт парковочных норм.
        
        Args:
            building_area: Площадь здания (м²)
            use_type: Тип использования ('residential', 'commercial', 'office', 'mixed_use')
            parking_ratio: Коэффициент парковки (%)
        
        Returns:
            Словарь с результатами расчёта парковочных норм
        """
        # Парковочные нормы по типам использования
        parking_norms = {
            'residential': 1.0,  # 1 место на 10 м²
            'commercial': 0.8,   # 0.8 места на 10 м²
            'office': 0.6,       # 0.6 места на 10 м²
            'mixed_use': 0.7,    # 0.7 места на 10 м²
            'retail': 1.2,       # 1.2 места на 10 м²
            'hospital': 1.5,     # 1.5 места на 10 м²
            'school': 0.5        # 0.5 места на 10 м²
        }
        
        # Коэффициент парковки
        parking_coeff = parking_norms.get(use_type, parking_norms['mixed_use'])
        
        # Площадь парковки
        parking_area = building_area * parking_ratio
        
        # Количество мест
        parking_spots = int(parking_area / 25)  # 25 м² на место
        
        self.urban_results['parking_requirements'] = {
            'building_area_m2': building_area,
            'use_type': use_type,
            'parking_ratio': parking_ratio,
            'parking_coefficient': parking_coeff,
            'parking_area_m2': parking_area,
            'parking_spots': parking_spots,
            'formula': 'Parking Spots = (Building Area * Parking Ratio) / 25'
        }
        
        print(f"✓ Парковочные нормы: {parking_spots} мест")
        return self.urban_results['parking_requirements']
    
    def calculate_accessibility(self, 
                                distance_to_transit: float,
                                distance_to_park: float,
                                distance_to_school: float,
                                distance_to_hospital: float) -> Dict[str, any]:
        """
        Расчёт доступности инфраструктуры.
        
        Args:
            distance_to_transit: Расстояние до общественного транспорта (м)
            distance_to_park: Расстояние до парка (м)
            distance_to_school: Расстояние до школы (м)
            distance_to_hospital: Расстояние до больницы (м)
        
        Returns:
            Словарь с результатами расчёта доступности
        """
        # Максимальные расстояния для хорошей доступности
        max_distances = {
            'transit': 800,
            'park': 500,
            'school': 1000,
            'hospital': 1500
        }
        
        # Оценка доступности (0-1)
        accessibility_scores = {}
        for facility, distance in [('transit', distance_to_transit),
                                    ('park', distance_to_park),
                                    ('school', distance_to_school),
                                    ('hospital', distance_to_hospital)]:
            max_dist = max_distances[facility]
            score = min(1.0, max_dist / distance) if distance > 0 else 1.0
            accessibility_scores[facility] = {
                'distance_m': distance,
                'max_distance_m': max_dist,
                'accessibility_score': score
            }
        
        # Общий индекс доступности
        total_score = sum(s['accessibility_score'] for s in accessibility_scores.values()) / 4
        
        self.urban_results['accessibility'] = {
            'transit': accessibility_scores['transit'],
            'park': accessibility_scores['park'],
            'school': accessibility_scores['school'],
            'hospital': accessibility_scores['hospital'],
            'overall_accessibility_index': total_score,
            'rating': 'Excellent' if total_score >= 0.9 else 
                      'Good' if total_score >= 0.75 else
                      'Satisfactory' if total_score >= 0.6 else
                      'Needs Improvement'
        }
        
        print(f"✓ Доступность инфраструктуры: {total_score:.2f} ({'Excellent' if total_score >= 0.9 else 'Good' if total_score >= 0.75 else 'Satisfactory'})")
        return self.urban_results['accessibility']
    
    def get_all_results(self) -> Dict[str, any]:
        """Получение всех результатов урбанистических расчётов."""
        return self.urban_results.copy()
    
    def save_results(self, output_path: str) -> None:
        """Сохранение результатов урбанистических расчётов."""
        import json
        results = self.get_all_results()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Результаты урбанистических расчётов сохранены в {output_path}")


if __name__ == "__main__":
    print("Urban Calculator инициализирован")
    print("Используйте методы для урбанистических расчётов:")
    print("  - calculate_far(total_floor_area, site_area)")
    print("  - calculate_population_density(population, area_m2)")
    print("  - calculate_parking_requirements(building_area, use_type, parking_ratio)")
    print("  - calculate_accessibility(distance_to_transit, distance_to_park, distance_to_school, distance_to_hospital)")
