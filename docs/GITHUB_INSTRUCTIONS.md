# 📤 Инструкция по работе с GitHub репозиторием

## ✅ Репозиторий создан и загружен!

**https://github.com/annamironets/water-green-infrastructure**

---

## 📁 Что загружено в репозиторий

### Исходный код (src/)
- `analysis/` — Анализ участка (рельеф, гидрология, растительность)
- `masterplan/` — Генеральный план (зоны, плотность, TOD)
- `detailed/` — Детальное проектирование (улицы, парки, здания)
- `evaluation/` — Оценка проекта (экосистемные услуги, устойчивость, стоимость)
- `cad_bim/` — CAD/BIM интеграция (экспорт в IFC, DWG, GeoJSON)
- `utils/` — Вспомогательные модули (данные, визуализация)
- `orchestration.py` — Главный скрипт оркестрации

### Тесты (tests/)
- `test_site_analyzer.py` — Тесты анализатора участка
- `test_masterplan.py` — Тесты генерального плана
- `test_detailed.py` — Тесты детального проектирования
- `test_evaluation.py` — Тесты оценки проекта
- `test_utils.py` — Тесты вспомогательных модулей
- `test_orchestration.py` — Тесты оркестрации

### Документация (docs/)
- `README.md` — Описание системы
- `INSTALLATION.md` — Установка и настройка
- `QUICK_START.md` — Быстрый старт
- `START_GUIDE.md` — Подробное руководство
- `JUPYTER_GUIDE.md` — Работа в Jupyter Notebook
- `VS_CODE_GUIDE.md` — Работа в VS Code
- `COMPARISON.md` — Jupyter vs VS Code
- `CHOOSE.md` — Как запустить?
- `examples.py` — 12 примеров использования

### Конфигурация
- `requirements.txt` — Зависимости
- `.gitignore` — Игнорирование файлов
- `README.md` — Главная страница

---

## 🚀 Как запустить систему

### Шаг 1: Клонирование репозитория

```bash
git clone https://github.com/annamironets/water-green-infrastructure.git
cd water-green-infrastructure
```

### Шаг 2: Установка зависимостей

```bash
pip install -r requirements.txt
```

### Шаг 3: Запуск системы

```bash
python src/orchestration.py
```

### Шаг 4: Проверка результатов

Откройте папку `output/` — там появятся:
- `site_analysis.json` — анализ участка
- `masterplan.json` — генеральный план
- `evaluation.json` — оценка проекта
- `green_zones.png` — визуализация зон

---

## 📚 Документация

### Для начинающих:

- [`QUICK_START.md`](QUICK_START.md) — **5 минут до первого запуска**
- [`START_GUIDE.md`](START_GUIDE.md) — **Подробное руководство**

### Для работы с кодом:

- [`JUPYTER_GUIDE.md`](JUPYTER_GUIDE.md) — **Работа в Jupyter Notebook**
- [`VS_CODE_GUIDE.md`](VS_CODE_GUIDE.md) — **Работа в VS Code**
- [`COMPARISON.md`](COMPARISON.md) — **Jupyter vs VS Code**

### Для разработчиков:

- [`README.md`](README.md) — **Описание системы**
- [`INSTALLATION.md`](INSTALLATION.md) — **Установка и настройка**
- [`examples.py`](examples.py) — **12 примеров использования**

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

## 📞 Поддержка

При возникновении вопросов:
1. Проверьте `docs/QUICK_START.md`
2. Посмотрите примеры в `docs/examples.py`
3. Проверьте логи в `output/`

---

## 📄 Лицензия

MIT License

---

## 🤝 Авторы

- **Анна Миронов** — разработка системы
- **Kimi Agent** — интеграция навыков ИИ-агентов

---

**Готово! Система полностью готова к использованию!** 🌳💧
