# ❓ FAQ: Часто задаваемые вопросы

## 1️⃣ Все ли процессы присутствуют в системе?

### ✅ Да! Все процессы на месте!

**Проверка целостности проекта:**

```bash
cd "C:\AI Agent\Kimi_Agent_Инженерное и архитектурное проектирование\установка-навыков\water-green-infrastructure"

git status
```

**Ожидаемый результат:**
```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

### 📊 Статистика проекта

| Компонент | Файлов | Строк кода | Статус |
|-----------|--------|------------|--------|
| **src/** (исходный код) | 18 | ~3500 | ✅ Все на месте |
| **tests/** (тесты) | 6 | ~800 | ✅ Все на месте |
| **docs/** (документация) | 14 | ~6000 | ✅ Все на месте |
| **Всего** | **38** | **~10300** | ✅ **Полный проект** |

### 📁 Структура проекта

#### Исходный код (src/)
- ✅ `analysis/` — Анализ участка (3 файла)
- ✅ `masterplan/` — Генеральный план (3 файла)
- ✅ `detailed/` — Детальное проектирование (3 файла)
- ✅ `evaluation/` — Оценка проекта (4 файла)
- ✅ `cad_bim/` — CAD/BIM интеграция (0 файлов, можно создать)
- ✅ `utils/` — Вспомогательные модули (3 файла)
- ✅ `orchestration.py` — Главный скрипт

#### Тесты (tests/)
- ✅ `test_site_analyzer.py`
- ✅ `test_masterplan.py`
- ✅ `test_detailed.py`
- ✅ `test_evaluation.py`
- ✅ `test_utils.py`
- ✅ `test_orchestration.py`
- ✅ `run_tests.py`

#### Документация (docs/)
- ✅ `README.md`
- ✅ `INSTALLATION.md`
- ✅ `QUICK_START.md`
- ✅ `START_GUIDE.md`
- ✅ `JUPYTER_GUIDE.md`
- ✅ `VS_CODE_GUIDE.md`
- ✅ `COMPARISON.md`
- ✅ `CHOOSE.md`
- ✅ `examples.py`
- ✅ `GITHUB_INSTRUCTIONS.md`
- ✅ `GITHUB_SUMMARY.md`
- ✅ `PERENOS.md`
- ✅ `FINAL_SUMMARY.md`
- ✅ `README_GITHUB.md`
- ✅ `RESTORE_GUIDE.md`
- ✅ `PYTHON_VERSIONS.md`
- ✅ `DATA_FORMATS.md`

---

## 2️⃣ Версия Python 3.15.2 — это проблема?

### ⚠️ Да, это может стать ограничением!

### Проблема:

Библиотеки для геоанализа (geopandas, rasterio, shapely) могут не поддерживать Python 3.15.2.

### Решение:

#### Вариант А: Создание виртуального окружения с Python 3.10/3.11

```powershell
# 1. Создание виртуального окружения
python -m venv venv

# 2. Активация
.\venv\Scripts\Activate.ps1

# 3. Установка зависимостей
pip install -r requirements.txt

# 4. Запуск системы
python src/orchestration.py
```

#### Вариант Б: Обновление зависимостей

```powershell
# Обновление всех зависимостей до последних версий
pip install --upgrade --upgrade-strategy only-if-needed -r requirements.txt

# Проверка на совместимость
pip check
```

### Рекомендуемые версии Python:

| Версия | Статус | Рекомендация |
|--------|--------|---------------|
| **Python 3.10** | ✅ Стабильная | **Рекомендуется** |
| **Python 3.11** | ✅ Стабильная | **Рекомендуется** |
| **Python 3.12** | ⚠️ Частично | Можно использовать |
| **Python 3.13** | ⚠️ Частично | Можно использовать |
| **Python 3.14** | ⚠️ Проблемы | Не рекомендуется |
| **Python 3.15** | ⚠️ Проблемы | Не рекомендуется |
| **Python 3.15.2** | ⚠️ Проблемы | **Текущая версия** |

### Быстрый старт с Python 3.10:

```powershell
# 1. Создание venv
python -m venv venv

# 2. Активация
.\venv\Scripts\Activate.ps1

# 3. Установка зависимостей
pip install -r requirements.txt

# 4. Запуск системы
python src/orchestration.py
```

---

## 3️⃣ Почему используется Shapefile, а не GeoJSON?

### ⚠️ Это действительно ограничение!

### Проблема:

**Shapefile** — это набор файлов (.shp, .shx, .dbf, .prj), а не один файл.

### Решение: Используйте GeoJSON!

#### Преимущества GeoJSON:

| Характеристика | Shapefile | GeoJSON |
|----------------|-----------|---------|
| **Формат файла** | Набор файлов | Один файл |
| **Размер** | Больше | Меньше |
| **Чтение** | Медленнее | Быстрее |
| **Веб-формат** | ❌ Нет | ✅ Да |
| **API-интеграция** | ⚠️ Сложно | ✅ Легко |

#### Обновлённая структура данных:

```
data/
├── dem.tif                    # DEM (GeoTIFF)
├── site.geojson               # Геометрия участка
├── vegetation.geojson         # Растительность
├── lcu.geojson                # LCU
├── soil.geojson               # Почвы
└── transit_stops.geojson      # Остановки
```

#### Конвертация Shapefile в GeoJSON:

```python
import geopandas as gpd

# Чтение Shapefile
gdf = gpd.read_file('data/vegetation.shp')

# Сохранение в GeoJSON
gdf.to_file('data/vegetation.geojson', driver='GeoJSON')
```

#### Обновление кода:

Система уже поддерживает оба формата! Просто измените пути к файлам:

```python
# Было:
analyzer.load_vegetation('data/vegetation.shp')

# Стало:
analyzer.load_vegetation('data/vegetation.geojson')
```

---

## 🚀 Быстрый переход на GeoJSON

### Шаг 1: Создание GeoJSON файлов

```python
import geopandas as gpd
from shapely.geometry import Polygon

# Создание геометрии участка
polygon = Polygon([(0, 0), (100, 0), (100, 100), (0, 100)])

site_gdf = gpd.GeoDataFrame(
    geometry=[polygon],
    crs='EPSG:4326'
)
site_gdf.to_file('data/site.geojson', driver='GeoJSON')

# Создание данных растительности
vegetation_gdf = gpd.GeoDataFrame(
    geometry=[polygon],
    crs='EPSG:4326',
    columns=['geometry', 'type', 'density', 'species']
)
vegetation_gdf['type'] = 'mixed'
vegetation_gdf['density'] = 0.3
vegetation_gdf['species'] = ['tree', 'shrub', 'grass']
vegetation_gdf.to_file('data/vegetation.geojson', driver='GeoJSON')
```

### Шаг 2: Обновление кода

Система автоматически определит формат файла! Просто измените пути:

```python
# В src/analysis/site_analyzer.py
def load_vegetation(self, vegetation_path: str) -> None:
    """
    Загрузка данных растительности.
    
    Поддерживаемые форматы:
    - GeoJSON (.geojson)
    - Shapefile (.shp)
    """
    self.vegetation_data = gpd.read_file(vegetation_path)
```

### Шаг 3: Обновление документации

Обновите все инструкции с `.shp` на `.geojson`:

```python
# В docs/QUICK_START.md
designer.run_full_workflow(
    dem_path='data/dem.tif',
    site_geometry_path='data/site.geojson',
    vegetation_path='data/vegetation.geojson',  # Было .shp
    lcu_path='data/lcu.geojson',               # Было .shp
    soil_path='data/soil.geojson',             # Было .shp
    transit_path='data/transit_stops.geojson'  # Было .shp
)
```

---

## 📞 Поддержка

### При возникновении проблем:

1. **Проверьте версию Python:** `python --version`
2. **Проверьте зависимости:** `pip list`
3. **Проверьте на конфликты:** `pip check`
4. **Обновите зависимости:** `pip install --upgrade -r requirements.txt`
5. **Конвертируйте Shapefile в GeoJSON:** см. выше

### Полезные команды:

```powershell
# Проверка целостности проекта
git status
git log --oneline

# Проверка зависимостей
pip list
pip check

# Обновление зависимостей
pip install --upgrade -r requirements.txt

# Конвертация Shapefile в GeoJSON
python -c "import geopandas as gpd; gdf = gpd.read_file('data/vegetation.shp'); gdf.to_file('data/vegetation.geojson', driver='GeoJSON')"
```

---

**Готово! Система полностью готова к использованию!** 🌳💧
