# 💻 Руководство по работе с VS Code

## 🎯 Преимущества VS Code

- **Мощный редактор** — подсветка синтаксиса, автодополнение
- **Интеграция с Python** — отладка, интерактивные окна
- **Git-интеграция** — контроль версий
- **Расширяемость** — тысячи плагинов
- **Бесплатный** — от Microsoft

## 📦 Установка

### Шаг 1: Скачивание VS Code

1. Перейдите на сайт: https://code.visualstudio.com/
2. Скачайте установщик для Windows
3. Установите по умолчанию

### Шаг 2: Установка расширений

Откройте VS Code и перейдите в **Extensions** (Ctrl+Shift+X):

#### Обязательно установить:

1. **Python** (Microsoft)
   - Подсветка синтаксиса
   - Автодополнение кода
   - Отладка Python
   
2. **Jupyter** (Microsoft)
   - Поддержка Jupyter Notebook
   - Визуализация графиков
   
3. **Pylance** (Microsoft)
   - Быстрая проверка кода
   - Умное автодополнение
   
4. **Python Docstring Generator** (Nneul)
   - Автоматическое создание документации

#### Полезно установить:

5. **GitLens** (GitKraken)
   - Продвинутый Git
   - История изменений
   
6. **Thunder Client**
   - Тестирование API
   
7. **Material Icon Theme**
   - Красивые иконки

### Шаг 3: Настройка Python

1. Откройте VS Code
2. Файл → Preferences → Python Interpreter
3. Выберите: `Python 3.15.2`

---

## 🚀 Первый запуск системы в VS Code

### Способ 1: Запуск через терминал VS Code

1. Откройте папку проекта в VS Code:
   - **File → Open Folder**
   - Выберите: `C:\AI Agent\Kimi_Agent_Инженерное и архитектурное проектирование\установка-навыков\water-green-infrastructure`

2. Откройте терминал в VS Code:
   - **View → Terminal** или `Ctrl+`` `

3. Установите зависимости:
   ```powershell
   pip install -r requirements.txt
   ```

4. Запустите систему:
   ```powershell
   python src/orchestration.py
   ```

### Способ 2: Запуск через отладчик

1. Откройте файл `src/orchestration.py`

2. Установите точку прерывания:
   - Кликните слева от строки кода
   - Или нажмите `F9`

3. Запустите отладку:
   - **Run → Start Debugging** или `F5`
   - Или нажмите кнопку "Play" в панели отладки

4. Следите за выполнением кода в окне отладки

### Способ 3: Запуск через Jupyter в VS Code

1. Откройте файл `src/orchestration.py`

2. Добавьте в начало файла:
   ```python
   %load_ext autoreload
   %autoreload 2
   ```

3. Запустите ячейки:
   - **Shift+Enter** — выполнить текущую ячейку
   - **Ctrl+Shift+Enter** — выполнить и перейти к следующей

---

## 📝 Создание Python файла

### Пример: `run_analysis.py`

Создайте файл `run_analysis.py` в папке проекта:

```python
"""
Скрипт для анализа водно-зелёной инфраструктуры
"""

import sys
import os

# Добавляем путь к модулям проекта
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.orchestration import WaterGreenInfrastructureDesigner

def main():
    """
    Главная функция для запуска анализа
    """
    print("=" * 60)
    print("АНАЛИЗ ВОДНО-ЗЕЛЁНОЙ ИНФРАСТРУКТУРЫ")
    print("=" * 60)
    
    # Создание экземпляра
    designer = WaterGreenInfrastructureDesigner()
    
    # Запуск полного рабочего процесса
    print("\n📊 Запуск анализа участка...")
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
    
    print("\n" + "=" * 60)
    print("✅ РАБОЧИЙ ПРОЦЕСС ЗАВЕРШЕН!")
    print("=" * 60)
    print("\nРезультаты сохранены в папке: output/")
    print("\nФайлы:")
    print("  - site_analysis.json")
    print("  - masterplan.json")
    print("  - evaluation.json")
    print("  - green_zones.png")
    print("  - ecosystem_services.png")
    print("  - masterplan.png")
    
    return results

if __name__ == "__main__":
    main()
```

### Запуск скрипта:

1. Откройте файл `run_analysis.py` в VS Code
2. Нажмите `F5` или **Run → Run Python File**
3. Следите за выводом в терминале

---

## 🎨 Визуализация в VS Code

### Способ 1: Через интерактивное окно

Добавьте в код:

```python
import matplotlib.pyplot as plt

# Создание графика
fig, axes = plt.subplots(2, 2, figsize=(12, 12))

# Визуализация данных
axes[0, 0].bar(['wetland', 'green', 'mixed', 'built'], [0.15, 0.25, 0.30, 0.30])
axes[0, 0].set_title('Распределение зон')
axes[0, 0].set_ylabel('Доля (%)')

axes[0, 1].pie([0.15, 0.25, 0.30, 0.30], labels=['wetland', 'green', 'mixed', 'built'])
axes[0, 1].set_title('Круговая диаграмма')

axes[1, 0].plot([1, 2, 3, 4], [10, 20, 15, 25])
axes[1, 0].set_title('Линейный график')

axes[1, 1].scatter([1, 2, 3, 4], [10, 20, 15, 25])
axes[1, 1].set_title('Точечный график')

plt.tight_layout()
plt.show()
```

### Способ 2: Экспорт в файл

```python
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2, figsize=(12, 12))
# ... код визуализации ...

plt.savefig('output/visualization.png', dpi=300, bbox_inches='tight')
print('✓ График сохранён в output/visualization.png')
```

### Способ 3: Открытие в браузере

```python
from PIL import Image

# Открытие изображения
img = Image.open('output/green_zones.png')
img.show()
```

---

## 🐛 Отладка в VS Code

### Настройка отладчика

1. Откройте `src/orchestration.py`

2. Установите точку прерывания:
   - Кликните слева от строки
   - Или нажмите `F9`

3. Запустите отладку:
   - **Run → Start Debugging** или `F5`

### Окна отладки:

- **Variables** — просмотр переменных
- **Call Stack** — стек вызовов
- **Watch** — отслеживание выражений
- **Breakpoints** — точки прерывания

### Пример отладки:

```python
# Вставьте перед ключевым блоком кода
import sys
sys.path.insert(0, 'src')

from src.analysis.site_analyzer import SiteAnalyzer

# Точка прерывания
analyzer = SiteAnalyzer()
analyzer.load_dem('data/dem.tif')

# Установите точку прерывания здесь
# (кликните слева от строки)

analyzer.load_site_geometry('data/site.geojson')

# Продолжить выполнение
# F5 или Continue
```

---

## 📊 Jupyter Notebook в VS Code

### Создание notebook

1. В VS Code нажмите: **File → New File**
2. Назовите файл `analysis.ipynb`
3. Вставьте код из `docs/JUPYTER_GUIDE.md`

### Работа с ячейками:

| Действие | Горячие клавиши |
|----------|-----------------|
| **Выполнить ячейку** | `Shift+Enter` |
| **Выделить ячейку** | `Shift+Стрелка` |
| **Добавить ячейку сверху** | `A` |
| **Добавить ячейку снизу** | `B` |
| **Выделить все ячейки** | `Ctrl+A` |
| **Выполнить все ячейки** | `Ctrl+Shift+Enter` |

### Форматирование:

- **Markdown** (описание): `M`
- **Код** (Python): `Y`
- **Код с выводом**: `E`

### Пример ячейки:

```python
# Анализ участка
from src.analysis.site_analyzer import SiteAnalyzer

analyzer = SiteAnalyzer()
analyzer.load_dem('data/dem.tif')
analyzer.load_site_geometry('data/site.geojson')

# Анализ крутизны
slope_results = analyzer.analyze_slope()
print(f"Средний наклон: {slope_results['statistics']['mean']:.2f}°")
```

---

## 💾 Управление проектом

### Git-интеграция

1. **Source Control** (Ctrl+Shift+G) — просмотр изменений
2. **Commit** — закоммитить изменения
3. **Push** — отправить на сервер

### Сравнение версий:

1. Откройте файл
2. **View → Git Lens**
3. Видите историю изменений

---

## 🎯 Полезные плагины

### Для работы с Python:

1. **Python** (Microsoft) — обязательно
2. **Pylance** — проверка кода
3. **Python Docstring Generator** — документация

### Для работы с Jupyter:

4. **Jupyter** — поддержка notebook
5. **Jupyter Keymap** — горячие клавиши

### Для работы с Git:

6. **GitLens** — продвинутый Git
7. **Git Graph** — визуализация истории

### Для визуализации:

8. **Material Icon Theme** — иконки
9. **One Dark Pro** — тема

---

## 🐛 Решение проблем

### Проблема: "Python interpreter not found"

**Решение:**
1. Файл → Preferences → Python Interpreter
2. Выберите: `Python 3.15.2`

### Проблема: "ModuleNotFoundError"

**Решение:**
```powershell
pip install -r requirements.txt
```

### Проблема: "Figure not displayed"

**Решение:**
```python
%matplotlib inline
```

### Проблема: "Slow autocomplete"

**Решение:**
1. Settings → Python → Analysis
2. Уменьшите количество проверок

---

## 📚 Полезные ресурсы

- [VS Code Documentation](https://code.visualstudio.com/docs)
- [Python in VS Code](https://code.visualstudio.com/docs/python/python-tutorial)
- [Jupyter in VS Code](https://code.visualstudio.com/docs/languages/jupyter)

---

## 🎓 Краткая шпаргалка

| Действие | Горячие клавиши |
|----------|-----------------|
| **Открыть файл** | `Ctrl+P` → введите имя |
| **Открыть папку** | `Ctrl+K` → `Ctrl+O` |
| **Терминал** | `Ctrl+`` ` |
| **Выполнить ячейку** | `Shift+Enter` |
| **Отладка** | `F5` |
| **Продолжить** | `F5` |
| **Шаг вперёд** | `F10` |
| **Шаг внутрь** | `F11` |
| **Поиск** | `Ctrl+F` |
| **Замена** | `Ctrl+H` |
| **Сохранить** | `Ctrl+S` |

---

**Удачи в работе с VS Code!** 💻🌳💧
