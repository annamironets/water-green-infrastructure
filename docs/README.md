# 🌳💧 Water-Green Infrastructure Design System

**Автоматизированная система проектирования водно-зелёной инфраструктуры**

---

## 📦 Репозиторий

**https://github.com/annamironets/water-green-infrastructure**

---

## 🚀 Быстрый старт

### Шаг 1: Клонирование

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

### Дополнительные руководства:

- [`PYTHON_VERSIONS.md`](PYTHON_VERSIONS.md) — **Версии Python и совместимость**
- [`DATA_FORMATS.md`](DATA_FORMATS.md) — **GeoJSON vs Shapefile**
- [`RESTORE_GUIDE.md`](RESTORE_GUIDE.md) — **Восстановление системы**
- [`FAQ.md`](FAQ.md) — **Часто задаваемые вопросы**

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
    vegetation_path='data/vegetation.geojson',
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

### Проблема: Python 3.15.2

**Решение:** Создайте виртуальное окружение с Python 3.10 или 3.11:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src/orchestration.py
```

### Проблема: Shapefile вместо GeoJSON

**Решение:** Используйте GeoJSON для всех векторных данных:

```python
import geopandas as gpd

# Чтение Shapefile
gdf = gpd.read_file('data/vegetation.shp')

# Сохранение в GeoJSON
gdf.to_file('data/vegetation.geojson', driver='GeoJSON')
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
4. Прочитайте `docs/FAQ.md`

---

## 📄 Лицензия

MIT License

---

## 🤝 Авторы

- **Анна Миронец** — разработка системы
- **Kimi Agent** — интеграция навыков ИИ-агентов

---

## 📊 Статистика проекта

| Компонент | Файлов | Строк кода |
|-----------|--------|------------|
| Исходный код | 18 | ~3500 |
| Тесты | 6 | ~800 |
| Документация | 18 | ~7000 |
| **Всего** | **42** | **~11300** |

---

**Готово! Система полностью готова к использованию!** 🌳💧
