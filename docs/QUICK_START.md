# 🚀 Быстрый старт (5 минут)

## ✅ Что у вас установлено

- **Python 3.15.2** ✓

## 🎯 Самый простой способ запустить

### Шаг 1: Откройте PowerShell

### Шаг 2: Перейдите в папку проекта

```powershell
cd "C:\AI Agent\Kimi_Agent_Инженерное и архитектурное проектирование\установка-навыков\water-green-infrastructure"
```

### Шаг 3: Установите зависимости

```powershell
pip install -r requirements.txt
```

### Шаг 4: Запустите систему

```powershell
python src/orchestration.py
```

### Шаг 5: Проверьте результаты

Откройте папку `output/` — там появятся:
- `site_analysis.json` — анализ участка
- `masterplan.json` — генеральный план  
- `evaluation.json` — оценка проекта
- `green_zones.png` — визуализация зон

---

## 📁 Структура проекта

```
water-green-infrastructure/
├── src/                    # Код системы
│   ├── analysis/          # Анализ участка
│   ├── masterplan/        # Генеральный план
│   ├── detailed/          # Детальное проектирование
│   ├── evaluation/        # Оценка проекта
│   └── orchestration.py   # Главный скрипт
├── data/                  # Входные данные
├── output/                # Результаты
└── docs/                  # Документация
```

---

## 🎨 Визуализация результатов

### Вариант 1: Через Python

```python
from PIL import Image
Image.open('output/green_zones.png').show()
```

### Вариант 2: Через браузер

Откройте файл `output/green_zones.png` — он откроется в браузере!

### Вариант 3: Через QGIS

1. Откройте QGIS
2. Layer → Add Layer → Add Vector Layer
3. Выберите `output/masterplan.geojson`

---

## 📊 Пример кода для запуска

Создайте файл `run.py`:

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
print(f"Результаты в: output/")
```

Запустите: `python run.py`

---

## 📚 Полная документация

- `docs/START_GUIDE.md` — подробное руководство
- `docs/README.md` — описание системы
- `docs/examples.py` — 12 примеров использования

---

**Готово! 🎉**
