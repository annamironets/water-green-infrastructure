"""
Оценщик устойчивости проекта
=============================

Модуль для оценки устойчивости водно-зелёной инфраструктуры.
"""

import numpy as np
from typing import Dict, List, Optional, Tuple


class SustainabilityScorer:
    """
    Класс для оценки устойчивости проекта.
    
    Функционал:
    - Оценка по LEED
    - Оценка по BREEAM
    - Комплексная оценка устойчивости
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация оценщика устойчивости.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.sustainability_results = {}
        
    def evaluate_leed(self, 
                      water_efficiency: float = 0.7,
                      energy_efficiency: float = 0.75,
                      materials_efficiency: float = 0.7,
                      indoor_environment: float = 0.8,
                      site_sustainability: float = 0.75) -> Dict[str, any]:
        """
        Оценка по LEED (Leadership in Energy and Environmental Design).
        
        Args:
            water_efficiency: Эффективность использования воды (0-1)
            energy_efficiency: Эффективность использования энергии (0-1)
            materials_efficiency: Эффективность использования материалов (0-1)
            indoor_environment: Качество внутренней среды (0-1)
            site_sustainability: Устойчивость участка (0-1)
        
        Returns:
            Словарь с результатами оценки LEED
        """
        # Общий балл LEED
        total_score = (water_efficiency + energy_efficiency + 
                      materials_efficiency + indoor_environment + 
                      site_sustainability) / 5
        
        # Категория LEED
        if total_score >= 0.9:
            leed_certification = 'LEED Platinum'
        elif total_score >= 0.8:
            leed_certification = 'LEED Gold'
        elif total_score >= 0.7:
            leed_certification = 'LEED Silver'
        else:
            leed_certification = 'LEED Certified'
        
        self.sustainability_results['leed'] = {
            'water_efficiency': water_efficiency,
            'energy_efficiency': energy_efficiency,
            'materials_efficiency': materials_efficiency,
            'indoor_environment': indoor_environment,
            'site_sustainability': site_sustainability,
            'total_score': total_score,
            'leed_certification': leed_certification,
            'points_estimate': int(total_score * 110)  # LEED имеет до 110 баллов
        }
        
        print(f"✓ LEED оценка: {leed_certification} ({total_score*100:.0f} баллов)")
        return self.sustainability_results['leed']
    
    def evaluate_breeam(self, 
                        energy_performance: float = 0.75,
                        water_performance: float = 0.7,
                        materials_performance: float = 0.7,
                        health_wellbeing: float = 0.8,
                        transport: float = 0.75,
                        waste: float = 0.7,
                        biodiversity: float = 0.8) -> Dict[str, any]:
        """
        Оценка по BREEAM (Building Research Establishment Environmental Assessment Method).
        
        Args:
            energy_performance: Энергоэффективность (0-1)
            water_performance: Водная эффективность (0-1)
            materials_performance: Материалы (0-1)
            health_wellbeing: Здоровье и благополучие (0-1)
            transport: Транспорт (0-1)
            waste: Отходы (0-1)
            biodiversity: Биоразнообразие (0-1)
        
        Returns:
            Словарь с результатами оценки BREEAM
        """
        # Общий балл BREEAM
        total_score = (energy_performance + water_performance + 
                      materials_performance + health_wellbeing + 
                      transport + waste + biodiversity) / 7
        
        # Категория BREEAM
        if total_score >= 0.85:
            breeam_certification = 'BREEAM Outstanding'
        elif total_score >= 0.75:
            breeam_certification = 'BREEAM Excellent'
        elif total_score >= 0.65:
            breeam_certification = 'BREEAM Very Good'
        elif total_score >= 0.55:
            breeam_certification = 'BREEAM Good'
        elif total_score >= 0.45:
            breeam_certification = 'BREEAM Standard'
        else:
            breeam_certification = 'BREEAM Pass'
        
        self.sustainability_results['breeam'] = {
            'energy_performance': energy_performance,
            'water_performance': water_performance,
            'materials_performance': materials_performance,
            'health_wellbeing': health_wellbeing,
            'transport': transport,
            'waste': waste,
            'biodiversity': biodiversity,
            'total_score': total_score,
            'breeam_certification': breeam_certification,
            'points_estimate': int(total_score * 100)  # BREEAM имеет до 100 баллов
        }
        
        print(f"✓ BREEAM оценка: {breeam_certification} ({total_score*100:.0f} баллов)")
        return self.sustainability_results['breeam']
    
    def calculate_sustainability_index(self, 
                                       ecosystem_services_score: float,
                                       social_benefits_score: float,
                                       economic_benefits_score: float,
                                       environmental_benefits_score: float) -> Dict[str, any]:
        """
        Расчёт индекса устойчивости.
        
        Args:
            ecosystem_services_score: Оценка экосистемных услуг (0-1)
            social_benefits_score: Социальные benefits (0-1)
            economic_benefits_score: Экономические benefits (0-1)
            environmental_benefits_score: Экологические benefits (0-1)
        
        Returns:
            Словарь с результатами расчёта индекса устойчивости
        """
        # Взвешенный индекс устойчивости
        weights = {
            'ecosystem': 0.35,
            'social': 0.25,
            'economic': 0.20,
            'environmental': 0.20
        }
        
        sustainability_index = (
            ecosystem_services_score * weights['ecosystem'] +
            social_benefits_score * weights['social'] +
            economic_benefits_score * weights['economic'] +
            environmental_benefits_score * weights['environmental']
        )
        
        self.sustainability_results['sustainability_index'] = {
            'ecosystem_services_score': ecosystem_services_score,
            'social_benefits_score': social_benefits_score,
            'economic_benefits_score': economic_benefits_score,
            'environmental_benefits_score': environmental_benefits_score,
            'weights': weights,
            'sustainability_index': sustainability_index,
            'rating': 'Excellent' if sustainability_index >= 0.8 else 
                       'Good' if sustainability_index >= 0.7 else
                       'Satisfactory' if sustainability_index >= 0.6 else
                       'Needs Improvement'
        }
        
        print(f"✓ Индекс устойчивости: {sustainability_index:.2f} ({'Excellent' if sustainability_index >= 0.8 else 'Good' if sustainability_index >= 0.7 else 'Satisfactory'})")
        return self.sustainability_results['sustainability_index']
    
    def get_all_results(self) -> Dict[str, any]:
        """Получение всех результатов оценки устойчивости."""
        return self.sustainability_results.copy()
    
    def save_results(self, output_path: str) -> None:
        """Сохранение результатов оценки устойчивости."""
        import json
        results = self.get_all_results()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Результаты оценки устойчивости сохранены в {output_path}")


if __name__ == "__main__":
    print("Sustainability Scorer инициализирован")
    print("Используйте методы для оценки устойчивости:")
    print("  - evaluate_leed(water_efficiency, energy_efficiency, materials_efficiency, indoor_environment, site_sustainability)")
    print("  - evaluate_breeam(energy_performance, water_performance, materials_performance, health_wellbeing, transport, waste, biodiversity)")
    print("  - calculate_sustainability_index(ecosystem_services_score, social_benefits_score, economic_benefits_score, environmental_benefits_score)")
