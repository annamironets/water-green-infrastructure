# 📁 Форматы данных: GeoJSON vs Shapefile

## 🤔 Почему используется Shapefile?

### Shapefile — это не один файл, а набор файлов!

**Shapefile** — это формат хранения геоданных, который состоит из нескольких файлов:

```
data/
├── vegetation.shp      # Геометрия (Geometry)
├── vegetation.shx      # Индекс (Index)
├── vegetation.dbf      # Атрибуты (Attributes)
├── vegetation.prj      # Система координат (Projection)
└── vegetation.cpg      # Кодировка (Encoding, опционально)
```

### GeoJSON — это один файл!

**GeoJSON** — это формат хранения геоданных в виде одного файла JSON:

```
data/
└── vegetation.geojson  # Всё в одном файле
```

---

## 📊 Сравнение форматов

| Характеристика | Shapefile | GeoJSON |
|----------------|-----------|---------|
| **Формат файла** | Набор файлов (.shp, .shx, .dbf, .prj) | Один файл (.geojson) |
| **Размер** | Больше (из-за нескольких файлов) | Меньше |
| **Чтение** | Медленнее | Быстрее |
| **Поддержка** | Все GIS-программы | Все GIS-программы |
| **Атрибуты** | В отдельном файле (.dbf) | Встроен в JSON |
| **Система координат** | В отдельном файле (.prj) | Встроен в JSON |
| **Кодировка** | В отдельном файле (.cpg) | Встроен в JSON |
| **Веб-формат** | ❌ Нет | ✅ Да |
| **API-интеграция** | ⚠️ Сложно | ✅ Легко |
| **Версионность** | ⚠️ Сложно | ✅ Легко |

---

## ✅ Почему GeoJSON лучше для современных проектов?

### Преимущества GeoJSON:

1. **Один файл** — проще хранить и передавать
2. **Встроенные метаданные** — CRS, кодировка в одном файле
3. **Веб-совместимость** — идеально для веб-приложений
4. **API-интеграция** — легко работать с REST API
5. **JSON-формат** — легко читать и писать
6. **Поддержка Unicode** — UTF-8 по умолчанию
7. **Вложенность** — можно хранить вложенные структуры

### Пример GeoJSON:

```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "properties": {
        "name": "Парк",
        "type": "park",
        "area": 5000
      },
      "geometry": {
        "type": "Polygon",
        "coordinates": [[
          [0, 0],
          [100, 0],
          [100, 100],
          [0, 100],
          [0, 0]
        ]]
      }
    }
  ]
}
```

---

## 🔄 Конвертация: Shapefile ↔ GeoJSON

### Из Shapefile в GeoJSON

```python
import geopandas as gpd

# Чтение Shapefile
gdf = gpd.read_file('data/vegetation.shp')

# Сохранение в GeoJSON
gdf.to_file('data/vegetation.geojson', driver='GeoJSON')
```

### Из GeoJSON в Shapefile

```python
import geopandas as gpd

# Чтение GeoJSON
gdf = gpd.read_file('data/vegetation.geojson')

# Сохранение в Shapefile
gdf.to_file('data/vegetation.shp', driver='ESRI Shapefile')
```

---

## 🎯 Рекомендация: Используйте GeoJSON!

### Обновите систему для работы с GeoJSON

#### Шаг 1: Обновите requirements.txt

```txt
# Добавить библиотеку для работы с GeoJSON
geopandas>=0.10.0
```

#### Шаг 2: Обновите входные данные

Создайте файлы GeoJSON вместо Shapefile:

```
data/
├── dem.tif                    # DEM (GeoTIFF)
├── site.geojson               # Геометрия участка
├── vegetation.geojson         # Растительность (вместо vegetation.shp)
├── lcu.geojson                # LCU (вместо lcu.shp)
├── soil.geojson               # Почвы (вместо soil.shp)
└── transit_stops.geojson      # Остановки (вместо transit_stops.shp)
```

#### Шаг 3: Обновите код

Система уже поддерживает оба формата! Просто измените пути к файлам:

```python
# Было:
analyzer.load_vegetation('data/vegetation.shp')

# Стало:
analyzer.load_vegetation('data/vegetation.geojson')
```

---

## 📋 Обновлённая структура данных

### Текущая структура (Shapefile):

```
data/
├── dem.tif                    # DEM (GeoTIFF)
├── site.shp                   # Геометрия участка
├── vegetation.shp             # Растительность
├── lcu.shp                    # LCU
├── soil.shp                   # Почвы
└── transit_stops.shp          # Остановки
```

### Обновлённая структура (GeoJSON):

```
data/
├── dem.tif                    # DEM (GeoTIFF)
├── site.geojson               # Геометрия участка
├── vegetation.geojson         # Растительность
├── lcu.geojson                # LCU
├── soil.geojson               # Почвы
└── transit_stops.geojson      # Остановки
```

---

## 🚀 Быстрый переход на GeoJSON

### Шаг 1: Создание GeoJSON файлов

```python
import geopandas as gpd
from shapely.geometry import Polygon, Point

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

## 📊 Преимущества перехода на GeoJSON

### Для разработчиков:

- ✅ Один файл вместо набора
- ✅ Встроенные метаданные
- ✅ Легче работать с API
- ✅ Проще хранить в Git

### Для пользователей:

- ✅ Проще передавать данные
- ✅ Лучше работает в вебе
- ✅ Проще редактировать
- ✅ Меньше проблем с версиями

### Для системы:

- ✅ Упрощённая структура
- ✅ Меньше файлов для управления
- ✅ Лучшая совместимость
- ✅ Проще документировать

---

## 🎯 Итоговая рекомендация

### Используйте GeoJSON для всех векторных данных!

| Тип данных | Рекомендуемый формат |
|------------|---------------------|
| **Векторные данные** | ✅ GeoJSON |
| **Растровые данные** | ✅ GeoTIFF |
| **BIM-модели** | ✅ IFC |
| **CAD-чертежи** | ✅ DWG |

---

## 📞 Поддержка

### Конвертация существующих Shapefile в GeoJSON

```python
import geopandas as gpd
import os

# Функция для конвертации всех Shapefile в GeoJSON
def convert_shapefile_to_geojson(shapefile_dir: str, geojson_dir: str):
    """
    Конвертирует все Shapefile в GeoJSON.
    """
    for filename in os.listdir(shapefile_dir):
        if filename.endswith('.shp'):
            shp_path = os.path.join(shapefile_dir, filename)
            base_name = os.path.splitext(filename)[0]
            geojson_path = os.path.join(geojson_dir, f"{base_name}.geojson")
            
            # Чтение Shapefile
            gdf = gpd.read_file(shp_path)
            
            # Сохранение в GeoJSON
            gdf.to_file(geojson_path, driver='GeoJSON')
            
            print(f"✓ Конвертирован: {filename} → {base_name}.geojson")

# Использование
convert_shapefile_to_geojson(
    'data',
    'data_geojson'
)
```

---

**Рекомендуется использовать GeoJSON для всех векторных данных!** 📁
