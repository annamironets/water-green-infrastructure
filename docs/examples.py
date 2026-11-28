"""
Примеры использования системы автоматизации проектирования водно-зелёной инфраструктуры
========================================================================================
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.orchestration import WaterGreenInfrastructureDesigner
from src.analysis.site_analyzer import SiteAnalyzer
from src.analysis.hydrology_analyzer import HydrologyAnalyzer
from src.analysis.vegetation_analyzer import VegetationAnalyzer
from src.masterplan.masterplan_designer import MasterplanDesigner
from src.masterplan.density_analyzer import DensityAnalyzer
from src.masterplan.tod_designer import TODDesigner
from src.detailed.street_designer import StreetDesigner
from src.detailed.public_space_designer import PublicSpaceDesigner
from src.detailed.architectural_designer import ArchitecturalDesigner
from src.evaluation.ecosystem_services_evaluator import EcosystemServicesEvaluator
from src.evaluation.sustainability_scorer import SustainabilityScorer
from src.evaluation.urban_calculator import UrbanCalculator
from src.evaluation.cost_estimator import CostEstimator
from src.utils.data_handler import DataHandler
from src.utils.visualization import Visualizer


def example_1_full_workflow():
    """
    Пример 1: Полный рабочий процесс проектирования
    """
    print("=" * 70)
    print("ПРИМЕР 1: ПОЛНЫЙ РАБОЧИЙ ПРОЦЕСС ПРОЕКТИРОВАНИЯ")
    print("=" * 70)
    
    # Создание экземпляра главного проектировщика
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
    
    print("\nРезультаты сохранены в директории 'output/'")
    print("Файлы:")
    print("  - output/site_analysis.json")
    print("  - output/hydrology_analysis.json")
    print("  - output/masterplan.json")
    print("  - output/detailed_design.json")
    print("  - output/evaluation.json")
    print("  - output/all_results.json")
    print("  - output/green_zones.png")
    print("  - output/ecosystem_services.png")
    print("  - output/masterplan.png")


def example_2_site_analysis():
    """
    Пример 2: Анализ участка
    """
    print("\n" + "=" * 70)
    print("ПРИМЕР 2: АНАЛИЗ УЧАСТКА")
    print("=" * 70)
    
    # Создание анализатора участка
    analyzer = SiteAnalyzer()
    
    # Загрузка DEM
    print("\n1. Загрузка DEM...")
    analyzer.load_dem('data/dem.tif')
    
    # Загрузка геометрии участка
    print("2. Загрузка геометрии участка...")
    analyzer.load_site_geometry('data/site.geojson')
    
    # Анализ крутизны склонов
    print("3. Анализ крутизны склонов...")
    slope_results = analyzer.analyze_slope()
    print(f"   Средний наклон: {slope_results['statistics']['mean']:.2f}°")
    
    # Анализ направления стока
    print("4. Анализ направления стока...")
    flow_results = analyzer.analyze_flow_direction()
    
    # Делинеация водосборного бассейна
    print("5. Делинеация водосборного бассейна...")
    watershed_results = analyzer.delineate_watershed((0, 0))
    print(f"   Площадь водосбора: {watershed_results['area']:.2f} м²")
    
    # Анализ растительности
    print("6. Анализ растительности...")
    veg_results = analyzer.analyze_vegetation('data/vegetation.shp')
    
    # Идентификация зон зелёной инфраструктуры
    print("7. Идентификация зон зелёной инфраструктуры...")
    zones_results = analyzer.identify_green_infrastructure_zones()
    print(f"   Зоны водно-болотных угодий: {zones_results['total_wetland_area']:.2f} м²")
    print(f"   Зоны дождевых садов: {zones_results['total_rain_garden_area']:.2f} м²")
    print(f"   Зоны открытых пространств: {zones_results['total_open_space_area']:.2f} м²")
    
    # Сохранение результатов
    analyzer.save_results('output/site_analysis.json')


def example_3_hydrology():
    """
    Пример 3: Гидрологический анализ
    """
    print("\n" + "=" * 70)
    print("ПРИМЕР 3: ГИДРОЛОГИЧЕСКИЙ АНАЛИЗ")
    print("=" * 70)
    
    # Создание гидрологического анализатора
    hydro = HydrologyAnalyzer()
    
    # Загрузка данных
    print("1. Загрузка данных...")
    hydro.load_land_use('data/lcu.shp')
    hydro.load_soil_data('data/soil.shp')
    
    # Расчёт коэффициентов стока
    print("2. Расчёт коэффициентов стока...")
    runoff_results = hydro.calculate_runoff_coefficient()
    print(f"   Средний коэффициент стока: {runoff_results['mean_runoff_coefficient']:.2f}")
    
    # Расчёт пикового расхода методом рациональным
    print("3. Расчёт пикового расхода...")
    rational_results = hydro.calculate_rational_method(
        rainfall_intensity=50,  # мм/ч
        drainage_area=10        # га
    )
    print(f"   Пиковый расход: {rational_results['peak_discharge_m3_per_s']:.2f} м³/с")
    
    # Расчёт времени концентрации
    print("4. Расчёт времени концентрации...")
    tc_results = hydro.calculate_time_of_concentration(
        slope=5,      # %
        length=500    # м
    )
    print(f"   Время концентрации: {tc_results['tc_minutes']:.2f} мин")
    
    # Расчёт скорости инфильтрации
    print("5. Расчёт скорости инфильтрации...")
    infiltration_results = hydro.calculate_infiltration_rate()
    print(f"   Средняя скорость инфильтрации: {infiltration_results['mean_infiltration_rate_mm_per_hour']:.1f} мм/ч")
    
    # Сохранение результатов
    hydro.save_results('output/hydrology_analysis.json')


def example_4_masterplan():
    """
    Пример 4: Проектирование генерального плана
    """
    print("\n" + "=" * 70)
    print("ПРИМЕР 4: ПРОЕКТИРОВАНИЕ ГЕНЕРАЛЬНОГО ПЛАНА")
    print("=" * 70)
    
    # Создание проектировщика генерального плана
    masterplan = MasterplanDesigner()
    
    # Загрузка данных
    print("1. Загрузка данных...")
    masterplan.load_site_geometry('data/site.geojson')
    masterplan.load_analysis_results('output/site_analysis.json')
    
    # Создание зон зелёной инфраструктуры
    print("2. Создание зон зелёной инфраструктуры...")
    zones = masterplan.create_green_infrastructure_zones(
        wetland_ratio=0.15,
        green_ratio=0.25,
        mixed_ratio=0.30,
        built_ratio=0.30
    )
    
    # Распределение зон
    print("3. Распределение зон по участку...")
    zone_distributions = masterplan.distribute_zones(zones)
    
    # Оптимизация водной инфраструктуры
    print("4. Оптимизация водной инфраструктуры...")
    water_infrastructure = masterplan.optimize_water_infrastructure(
        watershed_data=None,
        green_zones=zone_distributions.get('green', None)
    )
    
    # Создание генерального плана
    print("5. Создание генерального плана...")
    masterplan_results = masterplan.create_masterplan()
    
    # Экспорт генерального плана
    print("6. Экспорт генерального плана...")
    masterplan.export_masterplan('output/masterplan.geojson', 'geojson')
    
    # Сохранение результатов
    masterplan.save_results('output/masterplan.json')


def example_5_street_design():
    """
    Пример 5: Проектирование улиц
    """
    print("\n" + "=" * 70)
    print("ПРИМЕР 5: ПРОЕКТИРОВАНИЕ УЛИЦ")
    print("=" * 70)
    
    # Создание проектировщика улиц
    street = StreetDesigner()
    
    # Проектирование поперечного сечения
    print("1. Проектирование поперечного сечения...")
    cross_section = street.design_street_cross_section(
        street_width=20,
        sidewalk_width=3,
        planting_zone_width=2,
        bike_lane_width=1.5,
        parking_width=3
    )
    
    # Планирование уличных деревьев
    print("2. Планирование уличных деревьев...")
    tree_plan = street.plan_street_trees(
        street_length=500,
        tree_spacing=6,
        tree_species='Platanus × acerifolia',
        planting_side='both'
    )
    print(f"   Количество деревьев: {tree_plan['total_trees']}")
    print(f"   Покрытие кроной: {tree_plan['total_crown_area_m2']:.2f} м²")
    
    # Проектирование дождевых садов
    print("3. Проектирование дождевых садов...")
    rain_gardens = street.design_rain_gardens(
        street_length=500,
        garden_width=1.5,
        garden_spacing=10
    )
    print(f"   Количество садов: {rain_gardens['num_gardens']}")
    print(f"   Объём задерживаемой воды: {rain_gardens['water_retention_volume_m3']:.1f} м³")
    
    # Проектирование биодренажа
    print("4. Проектирование биодренажа...")
    bioswale = street.design_bioswale(
        street_length=500,
        bioswale_width=2,
        infiltration_rate=0.0001
    )
    print(f"   Площадь биодренажа: {bioswale['bioswale_area_m2']:.1f} м²")
    
    # Сохранение результатов
    street.save_results('output/street_design.json')


def example_6_public_space():
    """
    Пример 6: Проектирование общественных пространств
    """
    print("\n" + "=" * 70)
    print("ПРИМЕР 6: ПРОЕКТИРОВАНИЕ ОБЩЕСТВЕННЫХ ПРОСТРАНСТВ")
    print("=" * 70)
    
    # Создание проектировщика общественных пространств
    public_space = PublicSpaceDesigner()
    
    # Проектирование парка
    print("1. Проектирование парка...")
    park = public_space.design_park(
        park_area=10000,
        park_type='urban_park',
        green_ratio=0.7,
        water_ratio=0.15,
        built_ratio=0.15
    )
    print(f"   Тип: {park['park_type']}")
    print(f"   Зелёная зона: {park['green_area_m2']:.0f} м²")
    print(f"   Водная зона: {park['water_area_m2']:.0f} м²")
    
    # Проектирование водно-болотных угодий
    print("2. Проектирование водно-болотных угодий...")
    wetland = public_space.design_wetland(
        wetland_area=2000,
        wetland_type='constructed_wetland',
        depth_m=1.5
    )
    print(f"   Тип: {wetland['wetland_type']}")
    print(f"   Объём задерживаемой воды: {wetland['stormwater_capacity_m3']:.0f} м³")
    print(f"   Рекомендуемые растения: {', '.join(wetland['recommended_plants'])}")
    
    # Проектирование пешеходной площади
    print("3. Проектирование пешеходной площади...")
    plaza = public_space.design_plaza(
        plaza_area=500,
        plaza_type='pedestrian_plaza',
        green_ratio=0.3,
        water_feature=True
    )
    print(f"   Тип: {plaza['plaza_type']}")
    print(f"   Рекомендуемые элементы: {', '.join(plaza['recommended_amenities'])}")
    
    # Проектирование пешеходного маршрута
    print("4. Проектирование пешеходного маршрута...")
    path = public_space.design_walking_path(
        path_length=300,
        path_width=3,
        surface_type='permeable_pavement',
        green_corridor=True
    )
    print(f"   Тип покрытия: {path['surface_type']}")
    print(f"   Объём задерживаемой воды: {path['stormwater_capacity_m3']:.2f} м³")
    
    # Сохранение результатов
    public_space.save_results('output/public_space_design.json')


def example_7_architectural():
    """
    Пример 7: Архитектурное проектирование
    """
    print("\n" + "=" * 70)
    print("ПРИМЕР 7: АРХИТЕКТУРНОЕ ПРОЕКТИРОВАНИЕ")
    print("=" * 70)
    
    # Создание проектировщика архитектурных объектов
    arch = ArchitecturalDesigner()
    
    # Расчёт программы помещений
    print("1. Расчёт программы помещений...")
    space_program = arch.calculate_space_program(
        building_area=5000,
        use_types={
            'residential': 0.4,
            'commercial': 0.3,
            'office': 0.3
        }
    )
    print(f"   Общая площадь: {space_program['building_area_m2']} м²")
    for use_type, data in space_program['space_program'].items():
        print(f"   {use_type}: {data['area_m2']:.0f} м² ({data['ratio']*100:.0f}%)")
    
    # Расчёт парковочной вместимости
    print("2. Расчёт парковочной вместимости...")
    parking = arch.calculate_parking_capacity(
        building_area=5000,
        parking_ratio=0.1,
        parking_type='underground'
    )
    print(f"   Парковочная площадь: {parking['parking_area_m2']:.0f} м²")
    print(f"   Количество мест: {parking['total_capacity_spots']}")
    
    # Параметрическое проектирование
    print("3. Параметрическое проектирование...")
    parametric = arch.parametric_building_design(
        building_height=24,
        floor_count=6,
        footprint_shape='rectangle',
        aspect_ratio=1.5
    )
    print(f"   Площадь этажа: {parametric['floor_area_m2']:.0f} м²")
    print(f"   Ширина: {parametric['width_m']:.1f} м")
    print(f"   Длина: {parametric['length_m']:.1f} м")
    
    # Экспорт в IFC
    print("4. Экспорт в IFC...")
    building_data = {
        'spaces': [{'name': 'office', 'area': 500}],
        'walls': [{'length': 10, 'height': 3}],
        'windows': [{'width': 1.5, 'height': 1.5}],
        'doors': [{'width': 1, 'height': 2}]
    }
    arch.export_to_ifc(building_data, 'output/building.ifc')
    
    # Экспорт в DWG
    print("5. Экспорт в DWG...")
    arch.export_to_dwg(building_data, 'output/building.dwg')
    
    # Экспорт в GeoJSON
    print("6. Экспорт в GeoJSON...")
    arch.export_to_geojson(building_data, 'output/building.geojson')
    
    # Сохранение результатов
    arch.save_results('output/architectural_design.json')


def example_8_ecosystem_services():
    """
    Пример 8: Оценка экосистемных услуг
    """
    print("\n" + "=" * 70)
    print("ПРИМЕР 8: ОЦЕНКА ЭКОСИСТЕМНЫХ УСЛУГ")
    print("=" * 70)
    
    # Создание оценщика экосистемных услуг
    evaluator = EcosystemServicesEvaluator()
    
    # Оценка углеродного секвестрации
    print("1. Оценка углеродного секвестрации...")
    carbon = evaluator.evaluate_carbon_sequestration(
        green_area=12000,
        tree_density=10,
        carbon_sequestration_rate=15
    )
    print(f"   Количество деревьев: {carbon['num_trees']}")
    print(f"   Секвестрация CO2: {carbon['total_carbon_sequestration_kg_co2_per_year']:.0f} кг/год")
    
    # Оценка управления ливневыми стоками
    print("2. Оценка управления ливневыми стоками...")
    stormwater = evaluator.evaluate_stormwater_management(
        green_area=12000,
        infiltration_capacity=0.0001,
        rainfall_intensity=0.05
    )
    print(f"   Объём задерживаемой воды: {stormwater['water_retention_volume_m3']:.1f} м³")
    print(f"   Снижение стока: {stormwater['stormwater_reduction_percent']:.0f}%")
    
    # Оценка улучшения качества воды
    print("3. Оценка улучшения качества воды...")
    water_quality = evaluator.evaluate_water_quality_improvement(
        wetland_area=2000,
        pollution_load=100
    )
    print(f"   Очищаемые вещества: {list(water_quality['cleaned_pollutants'].keys())}")
    
    # Оценка поддержки биоразнообразия
    print("4. Оценка поддержки биоразнообразия...")
    biodiversity = evaluator.evaluate_biodiversity_support(
        green_area=12000,
        habitat_connectivity=0.8
    )
    print(f"   Поддерживаемые виды: {biodiversity['supported_species_estimate']}")
    
    # Оценка затенения и охлаждения
    print("5. Оценка затенения и охлаждения...")
    cooling = evaluator.evaluate_shade_and_cooling(
        canopy_coverage=30,
        urban_density=40
    )
    print(f"   Снижение температуры: {cooling['estimated_temp_reduction_c']:.1f}°C")
    
    # Комплексная оценка
    print("6. Комплексная оценка всех экосистемных услуг...")
    all_services = evaluator.evaluate_all_ecosystem_services(
        green_area=12000,
        wetland_area=2000,
        canopy_coverage=30,
        urban_density=40,
        tree_density=10,
        infiltration_capacity=0.0001,
        pollution_load=100,
        habitat_connectivity=0.8
    )
    
    # Сохранение результатов
    evaluator.save_results('output/ecosystem_services.json')


def example_9_sustainability():
    """
    Пример 9: Оценка устойчивости
    """
    print("\n" + "=" * 70)
    print("ПРИМЕР 9: ОЦЕНКА УСТОЙЧИВОСТИ")
    print("=" * 70)
    
    # Создание оценщика устойчивости
    scorer = SustainabilityScorer()
    
    # Оценка по LEED
    print("1. Оценка по LEED...")
    leed = scorer.evaluate_leed(
        water_efficiency=0.7,
        energy_efficiency=0.75,
        materials_efficiency=0.7,
        indoor_environment=0.8,
        site_sustainability=0.75
    )
    print(f"   Сертификация: {leed['leed_certification']}")
    print(f"   Баллы: {leed['points_estimate']}")
    
    # Оценка по BREEAM
    print("2. Оценка по BREEAM...")
    breeam = scorer.evaluate_breeam(
        energy_performance=0.75,
        water_performance=0.7,
        materials_performance=0.7,
        health_wellbeing=0.8,
        transport=0.75,
        waste=0.7,
        biodiversity=0.8
    )
    print(f"   Сертификация: {breeam['breeam_certification']}")
    print(f"   Баллы: {breeam['points_estimate']}")
    
    # Индекс устойчивости
    print("3. Индекс устойчивости...")
    sustainability_index = scorer.calculate_sustainability_index(
        ecosystem_services_score=0.8,
        social_benefits_score=0.75,
        economic_benefits_score=0.7,
        environmental_benefits_score=0.85
    )
    print(f"   Индекс: {sustainability_index['sustainability_index']:.2f}")
    print(f"   Рейтинг: {sustainability_index['rating']}")
    
    # Сохранение результатов
    scorer.save_results('output/sustainability.json')


def example_10_urban_calculator():
    """
    Пример 10: Урбанистические расчёты
    """
    print("\n" + "=" * 70)
    print("ПРИМЕР 10: УРБАНИСТИЧЕСКИЕ РАСЧЁТЫ")
    print("=" * 70)
    
    # Создание урбанистического калькулятора
    calculator = UrbanCalculator()
    
    # Расчёт FAR
    print("1. Расчёт FAR...")
    far = calculator.calculate_far(
        total_floor_area=5000,
        site_area=2000
    )
    print(f"   FAR: {far['far']:.2f}")
    print(f"   Категория: {far['far_category']}")
    
    # Расчёт плотности населения
    print("2. Расчёт плотности населения...")
    density = calculator.calculate_population_density(
        population=10000,
        area_m2=50000
    )
    print(f"   Плотность: {density['density_per_ha']:.0f} чел/га")
    print(f"   Категория: {density['density_category']}")
    
    # Расчёт парковочных норм
    print("3. Расчёт парковочных норм...")
    parking = calculator.calculate_parking_requirements(
        building_area=5000,
        use_type='mixed_use',
        parking_ratio=0.1
    )
    print(f"   Количество мест: {parking['parking_spots']}")
    
    # Расчёт доступности
    print("4. Расчёт доступности...")
    accessibility = calculator.calculate_accessibility(
        distance_to_transit=500,
        distance_to_park=300,
        distance_to_school=800,
        distance_to_hospital=1000
    )
    print(f"   Общий индекс: {accessibility['overall_accessibility_index']:.2f}")
    print(f"   Рейтинг: {accessibility['rating']}")
    
    # Сохранение результатов
    calculator.save_results('output/urban_calculator.json')


def example_11_cost_estimation():
    """
    Пример 11: Оценка стоимости
    """
    print("\n" + "=" * 70)
    print("ПРИМЕР 11: ОЦЕНКА СТОИМОСТИ")
    print("=" * 70)
    
    # Создание оценщика стоимости
    estimator = CostEstimator()
    
    # Оценка стоимости зелёной инфраструктуры
    print("1. Оценка стоимости зелёной инфраструктуры...")
    green_cost = estimator.estimate_green_infrastructure_cost(
        green_area=12000,
        green_type='mixed',
        tree_density=10
    )
    print(f"   Общая стоимость: {green_cost['total_cost']:,.0f} руб")
    
    # Оценка стоимости водной инфраструктуры
    print("2. Оценка стоимости водной инфраструктуры...")
    water_cost = estimator.estimate_water_infrastructure_cost(
        wetland_area=2000,
        water_type='constructed_wetland',
        depth_m=1.5
    )
    print(f"   Общая стоимость: {water_cost['total_cost']:,.0f} руб")
    
    # Оценка эксплуатационных расходов
    print("3. Оценка эксплуатационных расходов...")
    operating_cost = estimator.estimate_operating_cost(
        green_area=12000,
        wetland_area=2000,
        maintenance_frequency='annual'
    )
    print(f"   Эксплуатационные расходы: {operating_cost['total_operating_cost']:,.0f} руб/год")
    
    # Расчёт ROI
    print("4. Расчёт ROI...")
    roi = estimator.calculate_roi(
        total_investment=green_cost['total_cost'] + water_cost['total_cost'],
        annual_benefits=500000,
        project_lifetime=20
    )
    print(f"   ROI: {roi['roi_percent']:.1f}%")
    print(f"   Период окупаемости: {roi['payback_period_years']:.1f} лет")
    
    # Сохранение результатов
    estimator.save_results('output/cost_estimation.json')


def example_12_visualization():
    """
    Пример 12: Визуализация
    """
    print("\n" + "=" * 70)
    print("ПРИМЕР 12: ВИЗУАЛИЗАЦИЯ")
    print("=" * 70)
    
    # Создание визуализатора
    viz = Visualizer()
    
    # Визуализация зон зелёной инфраструктуры
    print("1. Визуализация зон зелёной инфраструктуры...")
    zones = {
        'wetland': None,
        'green': None,
        'mixed': None,
        'built': None
    }
    viz.plot_green_zones(
        zones=zones,
        title="Зоны зелёной инфраструктуры",
        output_path='output/green_zones.png'
    )
    
    # Визуализация экосистемных услуг
    print("2. Визуализация экосистемных услуг...")
    services = {
        'carbon_sequestration': {'total_carbon_sequestration_kg_co2_per_year': 180000},
        'stormwater_management': {'water_retention_volume_m3': 600},
        'water_quality': {'pollution_load_kg_per_year': 100},
        'biodiversity': {'biodiversity_index': 6},
        'shade_and_cooling': {'estimated_temp_reduction_c': 3.5}
    }
    viz.plot_ecosystem_services(
        services=services,
        title="Экосистемные услуги",
        output_path='output/ecosystem_services.png'
    )
    
    # Визуализация генерального плана
    print("3. Визуализация генерального плана...")
    masterplan = {
        'zones': {
            'wetland': {'ratio': 0.15},
            'green': {'ratio': 0.25},
            'mixed': {'ratio': 0.30},
            'built': {'ratio': 0.30}
        },
        'zone_distributions': {
            'wetland': None,
            'green': None,
            'mixed': None,
            'built': None
        }
    }
    viz.plot_masterplan(
        masterplan=masterplan,
        title="Генеральный план",
        output_path='output/masterplan.png'
    )
    
    # Сохранение всех фигур
    print("4. Сохранение всех фигур...")
    viz.save_all_figures('output')


if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("ПРИМЕРЫ ИСПОЛЬЗОВАНИЯ СИСТЕМЫ")
    print("Автоматизация проектирования водно-зелёной инфраструктуры")
    print("=" * 70)
    
    # Запуск всех примеров
    example_1_full_workflow()
    example_2_site_analysis()
    example_3_hydrology()
    example_4_masterplan()
    example_5_street_design()
    example_6_public_space()
    example_7_architectural()
    example_8_ecosystem_services()
    example_9_sustainability()
    example_10_urban_calculator()
    example_11_cost_estimation()
    example_12_visualization()
    
    print("\n" + "=" * 70)
    print("ВСЕ ПРИМЕРЫ ЗАВЕРШЕНЫ!")
    print("=" * 70)
    print("\nРезультаты сохранены в директории 'output/'")
    print("Файлы:")
    print("  - *.json - результаты расчётов")
    print("  - *.png - визуализации")
    print("  - *.ifc - BIM-модели")
    print("  - *.dwg - CAD-чертежи")
    print("  - *.geojson - ГИС-данные")
