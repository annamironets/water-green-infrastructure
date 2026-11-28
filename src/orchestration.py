"""
Главный скрипт оркестрации (Orchestration)
==========================================

Единый скрипт для автоматизации процесса проектирования водно-зелёной инфраструктуры.
"""

import sys
import os
import json
from typing import Dict, List, Optional

# Добавляем путь к модулям
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from analysis.site_analyzer import SiteAnalyzer
from analysis.hydrology_analyzer import HydrologyAnalyzer
from analysis.vegetation_analyzer import VegetationAnalyzer
from masterplan.masterplan_designer import MasterplanDesigner
from masterplan.density_analyzer import DensityAnalyzer
from masterplan.tod_designer import TODDesigner
from detailed.street_designer import StreetDesigner
from detailed.public_space_designer import PublicSpaceDesigner
from detailed.architectural_designer import ArchitecturalDesigner
from evaluation.ecosystem_services_evaluator import EcosystemServicesEvaluator
from evaluation.sustainability_scorer import SustainabilityScorer
from evaluation.urban_calculator import UrbanCalculator
from evaluation.cost_estimator import CostEstimator
from utils.data_handler import DataHandler
from utils.visualization import Visualizer


class WaterGreenInfrastructureDesigner:
    """
    Главный класс для автоматизации проектирования водно-зелёной инфраструктуры.
    
    Интегрирует все модули в единый рабочий процесс.
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация главного проектировщика.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.data_handler = DataHandler(project_dir)
        self.visualizer = Visualizer(project_dir)
        
        # Модули анализа
        self.site_analyzer = SiteAnalyzer(project_dir)
        self.hydrology_analyzer = HydrologyAnalyzer(project_dir)
        self.vegetation_analyzer = VegetationAnalyzer(project_dir)
        
        # Модули проектирования
        self.masterplan_designer = MasterplanDesigner(project_dir)
        self.density_analyzer = DensityAnalyzer(project_dir)
        self.tod_designer = TODDesigner(project_dir)
        
        self.street_designer = StreetDesigner(project_dir)
        self.public_space_designer = PublicSpaceDesigner(project_dir)
        self.architectural_designer = ArchitecturalDesigner(project_dir)
        
        # Модули оценки
        self.ecosystem_evaluator = EcosystemServicesEvaluator(project_dir)
        self.sustainability_scorer = SustainabilityScorer(project_dir)
        self.urban_calculator = UrbanCalculator(project_dir)
        self.cost_estimator = CostEstimator(project_dir)
        
        # Результаты
        self.results = {}
        
    def run_full_workflow(self, 
                          dem_path: str,
                          site_geometry_path: str,
                          vegetation_path: str = None,
                          lcu_path: str = None,
                          soil_path: str = None,
                          transit_path: str = None,
                          building_path: str = None,
                          output_dir: str = "output") -> Dict:
        """
        Запуск полного рабочего процесса проектирования.
        
        Args:
            dem_path: Путь к файлу DEM
            site_geometry_path: Путь к файлу геометрии участка
            vegetation_path: Путь к файлу растительности (опционально)
            lcu_path: Путь к файлу LCU (опционально)
            soil_path: Путь к файлу почв (опционально)
            transit_path: Путь к файлу остановок транспорта (опционально)
            building_path: Путь к файлу зданий (опционально)
            output_dir: Директория для сохранения результатов
        
        Returns:
            Словарь с результатами
        """
        print("=" * 60)
        print("ПОЛНЫЙ РАБОЧИЙ ПРОЦЕСС ПРОЕКТИРОВАНИЯ ВОДНО-ЗЕЛЁНОЙ ИНФРАСТРУКТУРЫ")
        print("=" * 60)
        
        # Этап 1: Анализ участка
        print("\n" + "=" * 60)
        print("ЭТАП 1: АНАЛИЗ УЧАСТКА")
        print("=" * 60)
        
        self._run_site_analysis(dem_path, site_geometry_path, vegetation_path)
        
        # Этап 2: Гидрологический анализ
        print("\n" + "=" * 60)
        print("ЭТАП 2: ГИДРОЛОГИЧЕСКИЙ АНАЛИЗ")
        print("=" * 60)
        
        self._run_hydrology_analysis(lcu_path, soil_path)
        
        # Этап 3: Проектирование генерального плана
        print("\n" + "=" * 60)
        print("ЭТАП 3: ПРОЕКТИРОВАНИЕ ГЕНЕРАЛЬНОГО ПЛАНА")
        print("=" * 60)
        
        self._run_masterplan_design()
        
        # Этап 4: Детальное проектирование
        print("\n" + "=" * 60)
        print("ЭТАП 4: ДЕТАЛЬНОЕ ПРОЕКТИРОВАНИЕ")
        print("=" * 60)
        
        self._run_detailed_design()
        
        # Этап 5: Оценка проекта
        print("\n" + "=" * 60)
        print("ЭТАП 5: ОЦЕНКА ПРОЕКТА")
        print("=" * 60)
        
        self._run_evaluation()
        
        # Этап 6: Визуализация
        print("\n" + "=" * 60)
        print("ЭТАП 6: ВИЗУАЛИЗАЦИЯ")
        print("=" * 60)
        
        self._run_visualization(output_dir)
        
        # Сохранение результатов
        print("\n" + "=" * 60)
        print("СОХРАНЕНИЕ РЕЗУЛЬТАТОВ")
        print("=" * 60)
        
        self._save_results(output_dir)
        
        print("\n" + "=" * 60)
        print("РАБОЧИЙ ПРОЦЕСС ЗАВЕРШЕН!")
        print("=" * 60)
        
        return self.results
    
    def _run_site_analysis(self, dem_path: str, site_geometry_path: str, vegetation_path: str = None):
        """Запуск анализа участка."""
        print(f"Загрузка DEM: {dem_path}")
        self.site_analyzer.load_dem(dem_path)
        
        print(f"Загрузка геометрии участка: {site_geometry_path}")
        self.site_analyzer.load_site_geometry(site_geometry_path)
        
        # Анализ крутизны
        print("Анализ крутизны склонов...")
        self.site_analyzer.analyze_slope()
        
        # Анализ направления стока
        print("Анализ направления стока...")
        self.site_analyzer.analyze_flow_direction()
        
        # Делинеация водосборного бассейна
        print("Делинеация водосборного бассейна...")
        self.site_analyzer.delineate_watershed((0, 0))
        
        # Анализ растительности (если есть)
        if vegetation_path:
            print(f"Анализ растительности: {vegetation_path}")
            self.site_analyzer.analyze_vegetation(vegetation_path)
        
        # Идентификация зон зелёной инфраструктуры
        print("Идентификация зон зелёной инфраструктуры...")
        self.site_analyzer.identify_green_infrastructure_zones()
        
        self.results['site_analysis'] = self.site_analyzer.get_all_results()
    
    def _run_hydrology_analysis(self, lcu_path: str = None, soil_path: str = None):
        """Запуск гидрологического анализа."""
        if lcu_path:
            print(f"Загрузка LCU: {lcu_path}")
            self.hydrology_analyzer.load_land_use(lcu_path)
        
        if soil_path:
            print(f"Загрузка данных о почвах: {soil_path}")
            self.hydrology_analyzer.load_soil_data(soil_path)
        
        print("Расчёт коэффициентов стока...")
        self.hydrology_analyzer.calculate_runoff_coefficient()
        
        print("Расчёт пикового расхода...")
        self.hydrology_analyzer.calculate_rational_method(rainfall_intensity=50, drainage_area=10)
        
        print("Расчёт времени концентрации...")
        self.hydrology_analyzer.calculate_time_of_concentration(slope=5, length=500)
        
        print("Расчёт скорости инфильтрации...")
        self.hydrology_analyzer.calculate_infiltration_rate()
        
        self.results['hydrology_analysis'] = self.hydrology_analyzer.get_all_results()
    
    def _run_masterplan_design(self):
        """Запуск проектирования генерального плана."""
        print("Создание зон зелёной инфраструктуры...")
        zones = self.masterplan_designer.create_green_infrastructure_zones()
        
        print("Распределение зон по участку...")
        zone_distributions = self.masterplan_designer.distribute_zones(zones)
        
        print("Оптимизация водной инфраструктуры...")
        water_infrastructure = self.masterplan_designer.optimize_water_infrastructure(
            watershed_data=None,
            green_zones=zone_distributions.get('green', None)
        )
        
        self.results['masterplan'] = self.masterplan_designer.get_all_results()
    
    def _run_detailed_design(self):
        """Запуск детального проектирования."""
        print("Проектирование улиц...")
        street_results = self.street_designer.design_street_cross_section(street_width=20)
        street_results = self.street_designer.plan_street_trees(street_length=500)
        street_results = self.street_designer.design_rain_gardens(street_length=500)
        
        print("Проектирование общественных пространств...")
        park_results = self.public_space_designer.design_park(park_area=10000)
        wetland_results = self.public_space_designer.design_wetland(wetland_area=2000)
        
        print("Архитектурное проектирование...")
        building_results = self.architectural_designer.calculate_space_program(
            building_area=5000,
            use_types={'residential': 0.4, 'commercial': 0.3, 'office': 0.3}
        )
        
        self.results['detailed_design'] = {
            'street_design': self.street_designer.get_all_results(),
            'public_space_design': self.public_space_designer.get_all_results(),
            'architectural_design': self.architectural_designer.get_all_results()
        }
    
    def _run_evaluation(self):
        """Запуск оценки проекта."""
        print("Оценка экосистемных услуг...")
        ecosystem_results = self.ecosystem_evaluator.evaluate_all_ecosystem_services(
            green_area=12000,
            wetland_area=2000,
            canopy_coverage=30,
            urban_density=40,
            tree_density=10,
            infiltration_capacity=0.0001,
            pollution_load=100,
            habitat_connectivity=0.8
        )
        
        print("Оценка устойчивости...")
        sustainability_results = self.sustainability_scorer.calculate_sustainability_index(
            ecosystem_services_score=0.8,
            social_benefits_score=0.75,
            economic_benefits_score=0.7,
            environmental_benefits_score=0.85
        )
        
        print("Урбанистические расчёты...")
        urban_results = self.urban_calculator.calculate_far(
            total_floor_area=5000,
            site_area=2000
        )
        
        print("Оценка стоимости...")
        cost_results = self.cost_estimator.estimate_green_infrastructure_cost(
            green_area=12000,
            green_type='mixed',
            tree_density=10
        )
        
        self.results['evaluation'] = {
            'ecosystem_services': self.ecosystem_evaluator.get_all_results(),
            'sustainability': self.sustainability_scorer.get_all_results(),
            'urban_calculator': self.urban_calculator.get_all_results(),
            'cost_estimation': self.cost_estimator.get_all_results()
        }
    
    def _run_visualization(self, output_dir: str):
        """Запуск визуализации."""
        print("Визуализация зон зелёной инфраструктуры...")
        self.visualizer.plot_green_zones(
            zones=self.results.get('masterplan', {}).get('zone_distributions', {}),
            title="Зоны зелёной инфраструктуры",
            output_path=f"{output_dir}/green_zones.png"
        )
        
        print("Визуализация экосистемных услуг...")
        self.visualizer.plot_ecosystem_services(
            services=self.results.get('evaluation', {}).get('ecosystem_services', {}),
            title="Экосистемные услуги",
            output_path=f"{output_dir}/ecosystem_services.png"
        )
        
        print("Визуализация генерального плана...")
        self.visualizer.plot_masterplan(
            masterplan=self.results.get('masterplan', {}),
            title="Генеральный план",
            output_path=f"{output_dir}/masterplan.png"
        )
    
    def _save_results(self, output_dir: str):
        """Сохранение результатов."""
        # Сохранение результатов анализа
        with open(f"{output_dir}/site_analysis.json", 'w', encoding='utf-8') as f:
            json.dump(self.results.get('site_analysis', {}), f, indent=2, ensure_ascii=False)
        
        # Сохранение результатов гидрологии
        with open(f"{output_dir}/hydrology_analysis.json", 'w', encoding='utf-8') as f:
            json.dump(self.results.get('hydrology_analysis', {}), f, indent=2, ensure_ascii=False)
        
        # Сохранение результатов генерального плана
        with open(f"{output_dir}/masterplan.json", 'w', encoding='utf-8') as f:
            json.dump(self.results.get('masterplan', {}), f, indent=2, ensure_ascii=False)
        
        # Сохранение результатов детального проектирования
        with open(f"{output_dir}/detailed_design.json", 'w', encoding='utf-8') as f:
            json.dump(self.results.get('detailed_design', {}), f, indent=2, ensure_ascii=False)
        
        # Сохранение результатов оценки
        with open(f"{output_dir}/evaluation.json", 'w', encoding='utf-8') as f:
            json.dump(self.results.get('evaluation', {}), f, indent=2, ensure_ascii=False)
        
        # Сохранение всех результатов
        with open(f"{output_dir}/all_results.json", 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Все результаты сохранены в {output_dir}/")


def main():
    """
    Главная функция для запуска полного рабочего процесса.
    
    Пример использования:
        designer = WaterGreenInfrastructureDesigner()
        results = designer.run_full_workflow(
            dem_path='data/dem.tif',
            site_geometry_path='data/site.geojson',
            vegetation_path='data/vegetation.shp',
            lcu_path='data/lcu.shp',
            soil_path='data/soil.shp',
            transit_path='data/transit_stops.shp',
            building_path='data/buildings.ifc',
            output_dir='output'
        )
    """
    print("Water-Green Infrastructure Design System v1.0.0")
    print("Автоматизированная система проектирования водно-зелёной инфраструктуры")
    print("=" * 60)
    
    # Пример запуска (в реальном проекте используйте свои данные)
    designer = WaterGreenInfrastructureDesigner()
    
    # Запуск полного рабочего процесса
    results = designer.run_full_workflow(
        dem_path='data/dem.tif',
        site_geometry_path='data/site.geojson',
        vegetation_path='data/vegetation.shp',
        lcu_path='data/lcu.shp',
        soil_path='data/soil.shp',
        transit_path='data/transit_stops.shp',
        building_path='data/buildings.ifc',
        output_dir='output'
    )
    
    return results


if __name__ == "__main__":
    main()
