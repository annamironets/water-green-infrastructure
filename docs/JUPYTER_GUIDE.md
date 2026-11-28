# 📓 Руководство по работе с Jupyter Notebook

## 🎯 Преимущества Jupyter Notebook

- **Интерактивная работа** — видите результаты сразу после каждого шага
- **Визуализация** — графики и таблицы отображаются прямо в ячейках
- **Документирование** — каждая ячейка может содержать комментарии
- **Пошаговый анализ** — удобно для исследования данных

## 📦 Установка

### Шаг 1: Установка Jupyter

Откройте PowerShell и выполните:

```powershell
pip install jupyter notebook
```

### Шаг 2: Проверка установки

```powershell
jupyter --version
```

### Шаг 3: Запуск Jupyter Notebook

```powershell
jupyter notebook
```

Откроется браузер с адресом: `http://localhost:8888`

Если браузер не открылся автоматически, перейдите вручную по ссылке.

---

## 📝 Создание первого Notebook

### Вариант 1: Через Jupyter

1. В Jupyter Notebook нажмите: **File → New → Python 3**
2. Или выполните в терминале:
   ```powershell
   jupyter notebook --notebook-dir=C:\AI Agent\Kimi_Agent_Инженерное и архитектурное проектирование\установка-навыков\water-green-infrastructure
   ```

### Вариант 2: Создание вручную

Создайте файл `analysis.ipynb` с следующим содержимым:

```json
{
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {},
      "source": [
        "# Анализ водно-зелёной инфраструктуры\n",
        "\n",
        "## Цель\n",
        "Провести анализ участка и спроектировать водно-зелёную инфраструктуру\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {},
      "outputs": [],
      "source": [
        "# Импорт необходимых библиотек\n",
        "import sys\n",
        "import os\n",
        "import numpy as np\n",
        "import pandas as pd\n",
        "import matplotlib.pyplot as plt\n",
        "\n",
        "# Добавляем путь к модулям проекта\n",
        "sys.path.insert(0, 'src')\n",
        "\n",
        "print('✓ Библиотеки загружены успешно!')"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {},
      "source": [
        "## Загрузка данных\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {},
      "outputs": [],
      "source": [
        "from src.analysis.site_analyzer import SiteAnalyzer\n",
        "\n",
        "# Создание анализатора участка\n",
        "analyzer = SiteAnalyzer()\n",
        "\n",
        "# Загрузка DEM\n",
        "analyzer.load_dem('data/dem.tif')\n",
        "\n",
        "# Загрузка геометрии участка\n",
        "analyzer.load_site_geometry('data/site.geojson')\n",
        "\n",
        "print('✓ Данные загружены!')"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {},
      "source": [
        "## Анализ участка\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {},
      "outputs": [],
      "source": [
        "# Анализ крутизны склонов\n",
        "slope_results = analyzer.analyze_slope()\n",
        "\n",
        "# Вывод результатов\n",
        "print(f\"Средний наклон: {slope_results['statistics']['mean']:.2f}°\")\n",
        "print(f\"Максимальный наклон: {slope_results['statistics']['max']:.2f}°\")\n",
        "print(f\"Минимальный наклон: {slope_results['statistics']['min']:.2f}°\")"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {},
      "source": [
        "## Визуализация результатов\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {},
      "outputs": [],
      "source": [
        "from src.utils.visualization import Visualizer\n",
        "\n",
        "# Создание визуализатора\n",
        "viz = Visualizer()\n",
        "\n",
        "# Визуализация зон зелёной инфраструктуры\n",
        "viz.plot_green_zones(\n",
        "    zones={'wetland': None, 'green': None, 'mixed': None, 'built': None},\n",
        "    title=\"Зоны зелёной инфраструктуры\",\n",
        "    output_path='output/green_zones.png'\n",
        ")\n",
        "\n",
        "print('✓ Визуализация сохранена!')"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {},
      "source": [
        "## Сохранение результатов\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {},
      "outputs": [],
      "source": [
        "# Сохранение результатов анализа\n",
        "analyzer.save_results('output/site_analysis.json')\n",
        "\n",
        "print('✓ Результаты сохранены в output/site_analysis.json')"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {},
      "source": [
        "## Вывод всех результатов\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {},
      "outputs": [],
      "source": [
        "# Вывод всех результатов анализа\n",
        "results = analyzer.get_all_results()\n",
        "\n",
        "# Отображение в виде таблицы\n",
        "pd.set_option('display.max_columns', None)\n",
        "pd.set_option('display.width', None)\n",
        "pd.set_option('display.max_colwidth', None)\n",
        "\n",
        "print(results)"
      ]
    }
  ],
  "metadata": {
    "kernelspec": {
      "display_name": "Python 3",
      "language": "python",
      "name": "python3"
    },
    "language_info": {
      "codemirror_mode": {
        "name": "ipython",
        "version": 3
      },
      "file_extension": ".py",
      "mimetype": "text/x-python",
      "name": "python",
      "nbconvert_exporter": "python",
      "pygments_lexer": "ipython3",
      "version": "3.15.2"
    }
  },
  "nbformat": 4,
  "nbformat_minor": 4
}
```

---

## 🎨 Работа с ячейками

### Основные команды:

| Действие | Горячие клавиши |
|----------|-----------------|
| **Выполнить ячейку** | `Ctrl+Enter` |
| **Выполнить и перейти вниз** | `Shift+Enter` |
| **Выделить ячейку** | `Shift+Стрелка` |
| **Удалить ячейку** | `Ctrl+Shift+Delete` |
| **Добавить ячейку сверху** | `A` |
| **Добавить ячейку снизу** | `B` |
| **Выделить все ячейки** | `Ctrl+A` |
| **Выполнить все ячейки** | `Ctrl+Shift+Enter` |

### Форматирование:

- **Markdown** (описание): `M`
- **Код** (Python): `Y`
- **Код с выводом**: `E`

---

## 📊 Примеры анализа в Jupyter

### Пример 1: Анализ участка

```python
from src.analysis.site_analyzer import SiteAnalyzer

# Создание анализатора
analyzer = SiteAnalyzer()

# Загрузка данных
analyzer.load_dem('data/dem.tif')
analyzer.load_site_geometry('data/site.geojson')

# Анализ крутизны
slope_results = analyzer.analyze_slope()
print(f"Средний наклон: {slope_results['statistics']['mean']:.2f}°")

# Анализ направления стока
flow_results = analyzer.analyze_flow_direction()

# Делинеация водосборного бассейна
watershed_results = analyzer.delineate_watershed((0, 0))
print(f"Площадь водосбора: {watershed_results['area']:.2f} м²")
```

### Пример 2: Проектирование генерального плана

```python
from src.masterplan.masterplan_designer import MasterplanDesigner

# Создание проектировщика
masterplan = MasterplanDesigner()

# Создание зон зелёной инфраструктуры
zones = masterplan.create_green_infrastructure_zones(
    wetland_ratio=0.15,
    green_ratio=0.25,
    mixed_ratio=0.30,
    built_ratio=0.30
)

print("Зоны созданы:")
for zone_name, zone_data in zones.items():
    print(f"  {zone_name}: {zone_data['ratio']*100:.0f}%")
```

### Пример 3: Оценка экосистемных услуг

```python
from src.evaluation.ecosystem_services_evaluator import EcosystemServicesEvaluator

# Создание оценщика
evaluator = EcosystemServicesEvaluator()

# Оценка углеродного секвестрации
carbon = evaluator.evaluate_carbon_sequestration(
    green_area=12000,
    tree_density=10,
    carbon_sequestration_rate=15
)

print(f"Секвестрация CO2: {carbon['total_carbon_sequestration_kg_co2_per_year']:.0f} кг/год")

# Оценка управления ливневыми стоками
stormwater = evaluator.evaluate_stormwater_management(
    green_area=12000,
    infiltration_capacity=0.0001,
    rainfall_intensity=0.05
)

print(f"Объём задерживаемой воды: {stormwater['water_retention_volume_m3']:.1f} м³")
```

### Пример 4: Визуализация

```python
from src.utils.visualization import Visualizer

# Создание визуализатора
viz = Visualizer()

# Визуализация экосистемных услуг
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

print('✓ Визуализация сохранена!')
```

---

## 💾 Сохранение и экспорт

### Сохранение notebook:

- **File → Save and Checkpoint** — сохранить и создать контрольную точку
- **File → Save and Restart Kernel** — сохранить и перезапустить ядро

### Экспорт результатов:

```python
# Экспорт в HTML
from nbconvert import HTMLExporter
from nbformat import read as read_nb

# Чтение notebook
with open('analysis.ipynb', 'r', encoding='utf-8') as f:
    nb = read_nb(f)

# Экспорт в HTML
exporter = HTMLExporter()
html, _ = exporter.from_notebook_node(nb)

# Сохранение
with open('output/analysis.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('✓ Notebook экспортирован в HTML!')
```

### Экспорт в PDF:

```python
# Установка
pip install nbconvert

# Экспорт в PDF
from nbconvert import PDFExporter

exporter = PDFExporter()
pdf, _ = exporter.from_notebook_node(nb)

with open('output/analysis.pdf', 'wb') as f:
    f.write(pdf)

print('✓ Notebook экспортирован в PDF!')
```

---

## 🎯 Полезные расширения для Jupyter

### Установка расширений:

```python
# В ячейке notebook выполните:
pip install jupyterlab jupyter_contrib_nbextensions
```

### Рекомендуемые расширения:

1. **Table of Contents** — навигация по notebook
2. **Code Prettifier** — форматирование кода
3. **Highlight Selected** — подсветка выбранного текста
4. **Auto-Run** — автоматическое выполнение при вводе

---

## 🐛 Решение проблем

### Проблема: "Kernel died"

**Решение:**
- Перезапустите ядро: **Kernel → Restart Kernel**
- Проверьте память: `import psutil; psutil.virtual_memory()`

### Проблема: "ModuleNotFoundError"

**Решение:**
```python
import sys
sys.path.insert(0, 'src')
```

### Проблема: "Figure not displayed"

**Решение:**
```python
%matplotlib inline
```

---

## 📚 Полезные ресурсы

- [Jupyter Documentation](https://jupyter.org/documentation)
- [Jupyter Notebook Tips](https://jupyter-notebook.readthedocs.io/en/stable/)
- [Python for Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/)

---

**Удачи в анализе водно-зелёной инфраструктуры!** 📓🌳💧
