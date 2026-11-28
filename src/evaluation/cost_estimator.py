"""
Оценщик стоимости проекта
==========================

Модуль для оценки стоимости водно-зелёной инфраструктуры.
"""

import numpy as np
from typing import Dict, List, Optional, Tuple


class CostEstimator:
    """
    Класс для оценки стоимости проекта.
    
    Функционал:
    - Оценка стоимости зелёной инфраструктуры
    - Оценка стоимости водных объектов
    - Оценка эксплуатационных расходов
    - ROI анализ
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация оценщика стоимости.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.cost_results = {}
        
    def estimate_green_infrastructure_cost(self, 
                                           green_area: float,
                                           green_type: str = 'mixed',
                                           tree_density: float = 10.0) -> Dict[str, any]:
        """
        Оценка стоимости зелёной инфраструктуры.
        
        Args:
            green_area: Площадь зелёной инфраструктуры (м²)
            green_type: Тип зелёной инфраструктуры ('park', 'street_trees', 'green_roof', 'mixed')
            tree_density: Плотность деревьев (деревьев/га)
        
        Returns:
            Словарь с результатами оценки стоимости
        """
        # Стоимость за м² по типам
        cost_per_m2 = {
            'park': 500,  # руб/м²
            'street_trees': 200,
            'green_roof': 1500,
            'mixed': 400
        }
        
        base_cost = green_area * cost_per_m2.get(green_type, cost_per_m2['mixed'])
        
        # Стоимость деревьев
        tree_cost = tree_density * 1000  # 1000 руб/дерево
        
        # Итого стоимость
        total_cost = base_cost + tree_cost
        
        self.cost_results['green_infrastructure_cost'] = {
            'green_area_m2': green_area,
            'green_type': green_type,
            'cost_per_m2': cost_per_m2.get(green_type, cost_per_m2['mixed']),
            'base_cost': base_cost,
            'tree_density': tree_density,
            'tree_cost': tree_cost,
            'total_cost': total_cost,
            'currency': 'RUB'
        }
        
        print(f"✓ Стоимость зелёной инфраструктуры: {total_cost:,.0f} руб")
        return self.cost_results['green_infrastructure_cost']
    
    def estimate_water_infrastructure_cost(self, 
                                           wetland_area: float,
                                           water_type: str = 'constructed_wetland',
                                           depth_m: float = 1.5) -> Dict[str, any]:
        """
        Оценка стоимости водной инфраструктуры.
        
        Args:
            wetland_area: Площадь водно-болотных угодий (м²)
            water_type: Тип водной инфраструктуры ('constructed_wetland', 'natural_wetland', 'bioswale')
            depth_m: Глубина (м)
        
        Returns:
            Словарь с результатами оценки стоимости
        """
        # Стоимость за м² по типам
        cost_per_m2 = {
            'constructed_wetland': 800,  # руб/м²
            'natural_wetland': 600,
            'bioswale': 400
        }
        
        base_cost = wetland_area * cost_per_m2.get(water_type, cost_per_m2['constructed_wetland'])
        
        # Стоимость водоснабжения
        water_volume = wetland_area * depth_m
        water_cost = water_volume * 50  # 50 руб/м³
        
        # Итого стоимость
        total_cost = base_cost + water_cost
        
        self.cost_results['water_infrastructure_cost'] = {
            'wetland_area_m2': wetland_area,
            'water_type': water_type,
            'depth_m': depth_m,
            'cost_per_m2': cost_per_m2.get(water_type, cost_per_m2['constructed_wetland']),
            'base_cost': base_cost,
            'water_volume_m3': water_volume,
            'water_cost': water_cost,
            'total_cost': total_cost,
            'currency': 'RUB'
        }
        
        print(f"✓ Стоимость водной инфраструктуры: {total_cost:,.0f} руб")
        return self.cost_results['water_infrastructure_cost']
    
    def estimate_operating_cost(self, 
                                green_area: float,
                                wetland_area: float,
                                maintenance_frequency: str = 'annual') -> Dict[str, any]:
        """
        Оценка эксплуатационных расходов.
        
        Args:
            green_area: Площадь зелёной инфраструктуры (м²)
            wetland_area: Площадь водно-болотных угодий (м²)
            maintenance_frequency: Частота обслуживания ('annual', 'semi_annual', 'quarterly')
        
        Returns:
            Словарь с результатами оценки эксплуатационных расходов
        """
        # Эксплуатационные расходы за м²
        operating_cost_per_m2 = {
            'annual': 50,
            'semi_annual': 100,
            'quarterly': 150
        }
        
        # Эксплуатационные расходы для водно-болотных угодий
        wetland_operating_cost_per_m2 = {
            'annual': 30,
            'semi_annual': 60,
            'quarterly': 90
        }
        
        # Итого эксплуатационные расходы
        green_operating_cost = green_area * operating_cost_per_m2.get(maintenance_frequency, operating_cost_per_m2['annual'])
        wetland_operating_cost = wetland_area * wetland_operating_cost_per_m2.get(maintenance_frequency, wetland_operating_cost_per_m2['annual'])
        
        total_operating_cost = green_operating_cost + wetland_operating_cost
        
        self.cost_results['operating_cost'] = {
            'green_area_m2': green_area,
            'wetland_area_m2': wetland_area,
            'maintenance_frequency': maintenance_frequency,
            'green_operating_cost_per_m2': operating_cost_per_m2.get(maintenance_frequency, operating_cost_per_m2['annual']),
            'wetland_operating_cost_per_m2': wetland_operating_cost_per_m2.get(maintenance_frequency, wetland_operating_cost_per_m2['annual']),
            'green_operating_cost': green_operating_cost,
            'wetland_operating_cost': wetland_operating_cost,
            'total_operating_cost': total_operating_cost,
            'currency': 'RUB',
            'period': 'year'
        }
        
        print(f"✓ Эксплуатационные расходы: {total_operating_cost:,.0f} руб/год")
        return self.cost_results['operating_cost']
    
    def calculate_roi(self, 
                      total_investment: float,
                      annual_benefits: float,
                      project_lifetime: int = 20) -> Dict[str, any]:
        """
        Расчёт возврата инвестиций (ROI).
        
        Args:
            total_investment: Общая инвестиция (руб)
            annual_benefits: Ежегодные benefits (руб)
            project_lifetime: Срок проекта (лет)
        
        Returns:
            Словарь с результатами расчёта ROI
        """
        # Общий возврат за срок проекта
        total_return = annual_benefits * project_lifetime
        
        # ROI
        roi = ((total_return - total_investment) / total_investment) * 100
        
        # Период окупаемости
        payback_period = total_investment / annual_benefits if annual_benefits > 0 else float('inf')
        
        # NPV (упрощённо, без дисконтирования)
        npv = total_return - total_investment
        
        self.cost_results['roi'] = {
            'total_investment': total_investment,
            'annual_benefits': annual_benefits,
            'project_lifetime_years': project_lifetime,
            'total_return': total_return,
            'roi_percent': roi,
            'payback_period_years': payback_period,
            'npv': npv,
            'currency': 'RUB'
        }
        
        print(f"✓ ROI: {roi:.1f}%, период окупаемости: {payback_period:.1f} лет")
        return self.cost_results['roi']
    
    def get_all_results(self) -> Dict[str, any]:
        """Получение всех результатов оценки стоимости."""
        return self.cost_results.copy()
    
    def save_results(self, output_path: str) -> None:
        """Сохранение результатов оценки стоимости."""
        import json
        results = self.get_all_results()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Результаты оценки стоимости сохранены в {output_path}")


if __name__ == "__main__":
    print("Cost Estimator инициализирован")
    print("Используйте методы для оценки стоимости:")
    print("  - estimate_green_infrastructure_cost(green_area, green_type, tree_density)")
    print("  - estimate_water_infrastructure_cost(wetland_area, water_type, depth_m)")
    print("  - estimate_operating_cost(green_area, wetland_area, maintenance_frequency)")
    print("  - calculate_roi(total_investment, annual_benefits, project_lifetime)")
