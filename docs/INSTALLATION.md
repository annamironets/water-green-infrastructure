# Установка и настройка

## Требования

- Python 3.8+
- pip или conda

## Установка зависимостей

### С помощью pip

```bash
pip install -r requirements.txt
```

### С помощью conda

```bash
conda install numpy geopandas rasterio matplotlib shapely
```

## Структура проекта

```
water-green-infrastructure/
├── src/                    # Исходный код
│   ├── __init__.py
│   ├── analysis/           # Модуль анализа участка
│   ├── masterplan/         # Модуль генерального плана
│   ├── detailed/           # Модуль детального проектирования
│   ├── evaluation/         # Модуль оценки проекта
│   ├── cad_bim/           # Модуль CAD/BIM интеграции
│   ├── utils/             # Вспомогательные модули
│   └── orchestration.py   # Главный скрипт
├── data/                   # Входные данные
├── output/                 # Результаты
├── tests/                  # Тесты
├── docs/                   # Документация
└── requirements.txt        # Зависимости
```

## Быстрый старт

### 1. Установка

```bash
pip install -r requirements.txt
```

### 2. Запуск полного рабочего процесса

```python
from src.orchestration import WaterGreenInfrastructureDesigner

# Создание экземпляра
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
```

### 3. Запуск примеров

```bash
python docs/examples.py
```

## Входные данные

### DEM (Цифровая модель рельефа)
- Формат: GeoTIFF
- Пример: `data/dem.tif`

### Геометрия участка
- Формат: GeoJSON или Shapefile
- Пример: `data/site.geojson`

### Растительность
- Формат: GeoJSON или Shapefile
- Пример: `data/vegetation.shp`

### LCU (Классификация землепользования)
- Формат: GeoJSON или Shapefile
- Пример: `data/lcu.shp`

### Почвы
- Формат: GeoJSON или Shapefile
- Пример: `data/soil.shp`

### Остановки транспорта
- Формат: GeoJSON или Shapefile
- Пример: `data/transit_stops.shp`

### Здания (BIM)
- Формат: IFC, Revit, DWG
- Пример: `data/buildings.ifc`

## Выходные данные

После запуска рабочего процесса в директории `output/` будут созданы:

- `site_analysis.json` - результаты анализа участка
- `hydrology_analysis.json` - гидрологические расчёты
- `masterplan.json` - генеральный план
- `detailed_design.json` - детальное проектирование
- `evaluation.json` - оценка проекта
- `all_results.json` - все результаты
- `green_zones.png` - визуализация зон
- `ecosystem_services.png` - визуализация экосистемных услуг
- `masterplan.png` - визуализация генерального плана

## Интеграция с CAD/BIM

### Экспорт в IFC (BIM)

```python
from src.detailed.architectural_designer import ArchitecturalDesigner

arch = ArchitecturalDesigner()
building_data = {
    'spaces': [{'name': 'office', 'area': 500}],
    'walls': [{'length': 10, 'height': 3}],
    'windows': [{'width': 1.5, 'height': 1.5}],
    'doors': [{'width': 1, 'height': 2}]
}
arch.export_to_ifc(building_data, 'building.ifc')
```

### Экспорт в DWG (CAD)

```python
arch.export_to_dwg(building_data, 'building.dwg')
```

### Экспорт в GeoJSON (ГИС)

```python
arch.export_to_geojson(building_data, 'building.geojson')
```

## Интеграция с ИИ-агентами

Система совместима со следующими навыками ИИ-агентов:

| Навык ИИ-агента | Модуль системы |
|-----------------|----------------|
| site-analysis | SiteAnalyzer |
| masterplan-design | MasterplanDesigner |
| street-design | StreetDesigner |
| public-space-design | PublicSpaceDesigner |
| architectural-design-workflow | ArchitecturalDesigner |
| design-evaluation | EcosystemServicesEvaluator, SustainabilityScorer |
| urban-calculator | UrbanCalculator |
| cost-estimation | CostEstimator |

## Примеры использования

См. файл `docs/examples.py` для подробных примеров использования всех модулей системы.

## Поддержка

При возникновении вопросов обращайтесь к документации в папке `docs/`.
