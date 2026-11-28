# 🚀 Руководство по запуску системы

## 📋 Что у вас установлено

✅ **Python 3.15.2** — готов к работе!

## 🎯 Варианты запуска

### Вариант 1: Запуск через Python (рекомендуется)

#### Шаг 1: Установка зависимостей

Откройте **PowerShell** или **Command Prompt** и выполните:

```powershell
# Перейдите в папку проекта
cd "C:\AI Agent\Kimi_Agent_Инженерное и архитектурное проектирование\установка-навыков\water-green-infrastructure"

# Установка зависимостей
pip install -r requirements.txt
```

#### Шаг 2: Запуск полного рабочего процесса

```powershell
# Запуск главного скрипта
python src/orchestration.py
```

#### Шаг 3: Просмотр результатов

Результаты появятся в папке `output/`:
- `site_analysis.json` — анализ участка
- `masterplan.json` — генеральный план
- `evaluation.json` — оценка проекта
- `green_zones.png` — визуализация зон
- `ecosystem_services.png` — экосистемные услуги

---

### Вариант 2: Запуск через Jupyter Notebook (для интерактивной работы)

#### Шаг 1: Установка Jupyter

```powershell
pip install jupyter notebook
```

#### Шаг 2: Создание notebook

Создайте файл `analysis.ipynb` с кодом:

```python
# Импорт модулей
import sys
import os
sys.path.insert(0, 'src')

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

print("✓ Рабочий процесс завершен!")
print(f"Результаты сохранены в: output/")
```

#### Шаг 3: Запуск Jupyter

```powershell
jupyter notebook
```

Откройте в браузере: `http://localhost:8888`

---

### Вариант 3: Запуск через VS Code (рекомендуется для разработчиков)

#### Шаг 1: Установка VS Code (если нет)

Скачайте: https://code.visualstudio.com/

#### Шаг 2: Установка расширений

В VS Code установите:
- **Python** (Microsoft)
- **Jupyter** (Microsoft)
- **Pylance** (Microsoft)

#### Шаг 3: Открытие проекта

1. Откройте VS Code
2. Файл → Открыть папку → Выберите папку проекта
3. Откройте файл `src/orchestration.py`
4. Нажмите `F5` или Ctrl+Shift+P → "Python: Run File"

---

### Вариант 4: Запуск через PyCharm

#### Шаг 1: Установка PyCharm (если нет)

Скачайте: https://www.jetbrains.com/pycharm/

#### Шаг 2: Открытие проекта

1. Откройте PyCharm
2. File → Open → Выберите папку проекта
3. В окне Project Structure добавьте зависимости из `requirements.txt`
4. Запустите `src/orchestration.py` через Run → Run 'orchestration'

---

### Вариант 5: Запуск через Anaconda (если установлен)

```powershell
# Создание нового окружения
conda create -n watergreen python=3.10
conda activate watergreen

# Установка зависимостей
pip install -r requirements.txt

# Запуск
python src/orchestration.py
```

---

## 📁 Структура папок

```
water-green-infrastructure/
├── src/                    # Исходный код
│   ├── __init__.py
│   ├── analysis/          # Анализ участка
│   ├── masterplan/        # Генеральный план
│   ├── detailed/          # Детальное проектирование
│   ├── evaluation/        # Оценка проекта
│   ├── cad_bim/          # CAD/BIM интеграция
│   ├── utils/            # Вспомогательные модули
│   └── orchestration.py   # Главный скрипт
├── data/                  # Входные данные (создайте сами)
├── output/                # Результаты (автоматически создается)
├── tests/                 # Тесты
├── docs/                  # Документация
│   ├── README.md
│   ├── INSTALLATION.md
│   ├── START_GUIDE.md     # ЭТОТ ФАЙЛ
│   └── examples.py        # Примеры использования
└── requirements.txt       # Зависимости
```

---

## 📊 Входные данные (как создать)

### 1. DEM (Цифровая модель рельефа)

Создайте файл `data/dem.tif`:

```python
# Пример создания DEM (для тестов)
import numpy as np
import rasterio
from rasterio.transform import from_bounds

# Создание DEM 100x100 метров
dem_data = np.random.rand(100, 100) * 100  # высоты от 0 до 100 м

# Сохранение в GeoTIFF
with rasterio.open(
    'data/dem.tif',
    'w',
    driver='GTiff',
    height=100,
    width=100,
    count=1,
    dtype=rasterio.float64,
    crs='EPSG:4326',
    transform=from_bounds(0, 0, 100, 100, 100, 100)
) as dst:
    dst.write(dem_data, 1)
```

### 2. Геометрия участка (GeoJSON)

```python
import json
import geopandas as gpd

# Создание геометрии участка
from shapely.geometry import Polygon

# Участник 100x100 метров
polygon = Polygon([(0, 0), (100, 0), (100, 100), (0, 100)])

# Сохранение в GeoJSON
gdf = gpd.GeoDataFrame(
    geometry=[polygon],
    crs='EPSG:4326'
)
gdf.to_file('data/site.geojson', driver='GeoJSON')
```

### 3. Растительность (Shapefile)

```python
# Создание данных растительности
vegetation_data = {
    'geometry': [polygon],
    'properties': {
        'type': 'mixed',
        'density': 0.3,
        'species': ['tree', 'shrub', 'grass']
    }
}

# Сохранение в GeoJSON (можно конвертировать в Shapefile)
with open('data/vegetation.shp', 'w') as f:
    json.dump(vegetation_data, f)
```

---

## 🎨 Визуализация результатов

### Через Python

```python
import matplotlib.pyplot as plt
from src.utils.visualization import Visualizer

# Создание визуализатора
viz = Visualizer()

# Визуализация зон
viz.plot_green_zones(
    zones={'wetland': None, 'green': None, 'mixed': None, 'built': None},
    title="Зоны зелёной инфраструктуры",
    output_path='output/green_zones.png'
)

# Открытие изображения
from PIL import Image
Image.open('output/green_zones.png').show()
```

### Через QGIS (рекомендуется)

1. Откройте QGIS
2. Добавьте слой: Layer → Add Layer → Add Vector Layer
3. Выберите файл `output/masterplan.geojson`
4. Наслаждайтесь визуализацией!

### Через ArcGIS Pro

1. Откройте ArcGIS Pro
2. Добавьте данные: Add Data → Select File
3. Выберите `output/masterplan.geojson`

---

## 📈 Примеры использования

### Пример 1: Полный рабочий процесс

```python
from src.orchestration import WaterGreenInfrastructureDesigner

designer = WaterGreenInfrastructureDesigner()
results = designer.run_full_workflow(
    dem_path='data/dem.tif',
    site_geometry_path='data/site.geojson',
    vegetation_path='data/vegetation.shp',
    output_dir='output'
)
```

### Пример 2: Только анализ участка

```python
from src.analysis.site_analyzer import SiteAnalyzer

analyzer = SiteAnalyzer()
analyzer.load_dem('data/dem.tif')
analyzer.load_site_geometry('data/site.geojson')
analyzer.analyze_slope()
analyzer.analyze_flow_direction()
analyzer.delineate_watershed((0, 0))
```

### Пример 3: Оценка экосистемных услуг

```python
from src.evaluation.ecosystem_services_evaluator import EcosystemServicesEvaluator

evaluator = EcosystemServicesEvaluator()
results = evaluator.evaluate_all_ecosystem_services(
    green_area=12000,
    wetland_area=2000,
    canopy_coverage=30,
    urban_density=40
)
```

---

## 🐛 Решение проблем

### Проблема: "ModuleNotFoundError: No module named 'geopandas'"

**Решение:**
```powershell
pip install geopandas rasterio matplotlib shapely
```

### Проблема: "No module named 'numpy'"

**Решение:**
```powershell
pip install numpy
```

### Проблема: "No space left on device"

**Решение:**
```powershell
# Очистка кэша pip
pip cache purge

# Проверка места на диске
dir C:\
```

---

## 📞 Поддержка

Если возникли вопросы:
1. Проверьте `docs/README.md`
2. Посмотрите примеры в `docs/examples.py`
3. Проверьте логи в `output/`

---

## ✅ Чек-лист перед запуском

- [ ] Python 3.8+ установлен
- [ ] Зависимости установлены (`pip install -r requirements.txt`)
- [ ] Папка `data/` создана (можно с тестовыми данными)
- [ ] Папка `output/` существует (создастся автоматически)
- [ ] Выбран способ запуска (Python, Jupyter, VS Code, PyCharm)

---

**Удачи в проектировании водно-зелёной инфраструктуры!** 🌳💧
