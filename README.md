# 🌳💧 Water-Green Infrastructure Design System

**Автоматизированная система проектирования водно-зелёной инфраструктуры с интеграцией CAD/BIM и использованием ИИ-агентов**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-green.svg)](README.md)

---

## 📋 Описание

Эта система автоматизирует процесс проектирования водно-зелёной инфраструктуры, включая:

- **Анализ участка**: рельеф (DEM), гидрология, растительность
- **Генеральный план**: распределение зон, плотность застройки, TOD
- **Детальное проектирование**: улицы с озеленением, парки, водно-болотные угодья
- **Оценка проекта**: экосистемные услуги, устойчивость (LEED/BREEAM), стоимость
- **CAD/BIM интеграция**: экспорт в IFC, DWG, GeoJSON

---

## 🚀 Быстрый старт

### Шаг 1: Установка зависимостей

```bash
pip install -r requirements.txt
```

### Шаг 2: Запуск системы

```bash
python src/orchestration.py
```

### Шаг 3: Проверка результатов

Откройте папку `output/` — там появятся:
- `site_analysis.json` — анализ участка
- `masterplan.json` — генеральный план
- `evaluation.json` — оценка проекта
- `green_zones.png` — визуализация зон

---

## 📁 Структура проекта

```
water-green-infrastructure/
├── src/                    # Исходный код
│   ├── analysis/          # Анализ участка (рельеф, гидрология)
│   ├── masterplan/        # Генеральный план (зоны, плотность)
│   ├── detailed/          # Детальное проектирование (улицы, парки)
│   ├── evaluation/        # Оценка (экосистемные услуги, стоимость)
│   ├── cad_bim/          # CAD/BIM интеграция (экспорт в IFC, DWG)
│   ├── utils/            # Вспомогательные модули
│   └── orchestration.py   # Главный скрипт
├── data/                  # Входные данные
├── output/                # Результаты
├── tests/                 # Тесты
└── docs/                  # Документация
```

---

## 🎯 Интеграция с ИИ-агентами

Система использует установленные навыки:

| Навык ИИ-агента | Модуль системы |
|-----------------|----------------|
| `site-analysis` | `SiteAnalyzer` |
| `masterplan-design` | `MasterplanDesigner` |
| `street-design` | `StreetDesigner` |
| `public-space-design` | `PublicSpaceDesigner` |
| `architectural-design-workflow` | `ArchitecturalDesigner` |
| `design-evaluation` | `EcosystemServicesEvaluator`, `SustainabilityScorer` |
| `urban-calculator` | `UrbanCalculator` |
| `cost-estimation` | `CostEstimator` |

---

## 📚 Документация

### Для начинающих:

- [`QUICK_START.md`](docs/QUICK_START.md) — **5 минут до первого запуска**
- [`START_GUIDE.md`](docs/START_GUIDE.md) — **Подробное руководство**

### Для работы с кодом:

- [`JUPYTER_GUIDE.md`](docs/JUPYTER_GUIDE.md) — **Работа в Jupyter Notebook**
- [`VS_CODE_GUIDE.md`](docs/VS_CODE_GUIDE.md) — **Работа в VS Code**
- [`COMPARISON.md`](docs/COMPARISON.md) — **Jupyter vs VS Code**

### Для разработчиков:

- [`README.md`](docs/README.md) — **Описание системы**
- [`INSTALLATION.md`](docs/INSTALLATION.md) — **Установка и настройка**
- [`examples.py`](docs/examples.py) — **12 примеров использования**

---

## 🎨 Визуализация результатов

### Вариант 1: Через Python

```python
from PIL import Image
Image.open('output/green_zones.png').show()
```

### Вариант 2: Через браузер

Просто откройте файл `output/green_zones.png` — он откроется в браузере!

### Вариант 3: Через QGIS

1. Откройте QGIS
2. Layer → Add Layer → Add Vector Layer
3. Выберите `output/masterplan.geojson`

---

## 📊 Пример кода

```python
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
    output_dir='output'
)

print("✓ Рабочий процесс завершен!")
```

---

## 🐛 Решение проблем

### Проблема: "ModuleNotFoundError: No module named 'geopandas'"

**Решение:**
```bash
pip install geopandas rasterio matplotlib shapely
```

### Проблема: "No space left on device"

**Решение:**
```bash
pip cache purge
```

---

## 📞 Поддержка

При возникновении вопросов:
1. Проверьте `docs/QUICK_START.md`
2. Посмотрите примеры в `docs/examples.py`
3. Проверьте логи в `output/`

---

## 🎓 Краткое резюме

| Функционал | Описание |
|------------|----------|
| **Анализ участка** | DEM, крутизна склонов, водосборные бассейны |
| **Генеральный план** | Зоны (водные, зелёные, смешанные), плотность, TOD |
| **Детальное проектирование** | Улицы с озеленением, дождевые сады, парки |
| **Оценка проекта** | Экосистемные услуги, LEED/BREEAM, ROI |
| **CAD/BIM** | Экспорт в IFC, DWG, GeoJSON |

---

## 📄 Лицензия

MIT License

---

## 🤝 Авторы

- **Анна Миронов** — разработка системы
- **Kimi Agent** — интеграция навыков ИИ-агентов

---

**Готово! Система полностью готова к использованию!** 🌳💧
