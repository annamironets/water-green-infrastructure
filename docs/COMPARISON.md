# 📊 Сравнение: Jupyter Notebook vs VS Code

## 🎯 Что выбрать?

### Jupyter Notebook — для:
- ✅ **Интерактивного анализа** — видите результаты сразу
- ✅ **Исследования данных** — пошаговое изучение
- ✅ **Презентаций** — красивая документация
- ✅ **Обучения** — понятная структура
- ✅ **Быстрых экспериментов** — пробуйте разные варианты

### VS Code — для:
- ✅ **Разработки** — полный контроль над кодом
- ✅ **Отладки** — точки прерывания, переменные
- ✅ **Git-контроля** — история версий
- ✅ **Больших проектов** — организация файлов
- ✅ **Долгосрочной работы** — стабильность

---

## 📦 Установка

### Jupyter Notebook:
```powershell
pip install jupyter notebook
jupyter notebook
```

### VS Code:
1. Скачайте: https://code.visualstudio.com/
2. Установите расширения: Python, Jupyter, Pylance

---

## 🚀 Быстрый старт

### Jupyter Notebook:

1. Запустите: `jupyter notebook`
2. Откройте: `analysis.ipynb`
3. Выполните ячейки: `Shift+Enter`

### VS Code:

1. Откройте папку проекта
2. Откройте файл: `src/orchestration.py`
3. Запустите: `F5` или `Ctrl+Shift+P → Python: Run File`

---

## 📝 Структура работы

### Jupyter Notebook:

```
# Ячейка 1: Импорт
import sys
sys.path.insert(0, 'src')

# Ячейка 2: Загрузка данных
analyzer = SiteAnalyzer()
analyzer.load_dem('data/dem.tif')

# Ячейка 3: Анализ
slope_results = analyzer.analyze_slope()
print(f"Средний наклон: {slope_results['statistics']['mean']:.2f}°")

# Ячейка 4: Визуализация
viz.plot_green_zones(...)
```

### VS Code:

```python
# Файл: run_analysis.py
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.orchestration import WaterGreenInfrastructureDesigner

def main():
    designer = WaterGreenInfrastructureDesigner()
    results = designer.run_full_workflow(...)
    return results

if __name__ == "__main__":
    main()
```

---

## 🎨 Визуализация

### Jupyter Notebook:

```python
%matplotlib inline

import matplotlib.pyplot as plt
fig, axes = plt.subplots(2, 2, figsize=(12, 12))
# ... код ...
plt.show()  # График отображается сразу
```

### VS Code:

```python
import matplotlib.pyplot as plt
fig, axes = plt.subplots(2, 2, figsize=(12, 12))
# ... код ...
plt.savefig('output/visualization.png')  # Сохраняется в файл
plt.show()  # Открывается в отдельном окне
```

---

## 💾 Сохранение

### Jupyter Notebook:

- **File → Save and Checkpoint** — сохранить + контрольная точка
- **File → Save and Restart Kernel** — сохранить + перезапуск

### VS Code:

- **Ctrl+S** — сохранить
- **Git** — коммитить изменения

---

## 🐛 Отладка

### Jupyter Notebook:

- Используйте `print()` для вывода
- Используйте `%debug` для отладчика

### VS Code:

- Установите точки прерывания (`F9`)
- Запустите отладку (`F5`)
- Следите за переменными в окне Variables

---

## 📊 Примеры кода

### Jupyter Notebook:

```python
# Ячейка 1: Анализ участка
from src.analysis.site_analyzer import SiteAnalyzer
analyzer = SiteAnalyzer()
analyzer.load_dem('data/dem.tif')

# Ячейка 2: Вывод результатов
print(f"Средний наклон: {slope_results['statistics']['mean']:.2f}°")

# Ячейка 3: Визуализация
viz.plot_green_zones(...)
```

### VS Code:

```python
# Файл: analysis.py
from src.analysis.site_analyzer import SiteAnalyzer

def analyze_site(dem_path, site_path):
    analyzer = SiteAnalyzer()
    analyzer.load_dem(dem_path)
    analyzer.load_site_geometry(site_path)
    return analyzer.analyze_slope()

# Файл: run.py
results = analyze_site('data/dem.tif', 'data/site.geojson')
print(f"Средний наклон: {results['statistics']['mean']:.2f}°")
```

---

## 🎯 Рекомендации по выбору

### Выбирайте Jupyter Notebook, если:

- Вы делаете **исследование данных**
- Нужно **пошаговое объяснение**
- Планируете **презентацию**
- Работаете **в одиночку**
- Нужно **быстро протестировать**

### Выбирайте VS Code, если:

- Вы **разрабатываете проект**
- Нужно **отлаживать код**
- Работаете в **команде**
- Используете **Git**
- Планируете **долгосрочную работу**

---

## 🔄 Можно ли использовать оба?

**Да!** Вот как:

1. **Исследование** — Jupyter Notebook
   - Быстро протестировать идеи
   - Визуализировать результаты
   
2. **Разработка** — VS Code
   - Написать чистый код
   - Добавить отладку
   
3. **Презентация** — Jupyter Notebook
   - Красивая документация
   - Интерактивные графики

---

## 📚 Полезные ресурсы

### Jupyter Notebook:

- [Jupyter Documentation](https://jupyter.org/documentation)
- [Python for Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/)

### VS Code:

- [VS Code Documentation](https://code.visualstudio.com/docs)
- [Python in VS Code](https://code.visualstudio.com/docs/python/python-tutorial)

---

## 🎓 Краткое резюме

| Критерий | Jupyter Notebook | VS Code |
|----------|------------------|---------|
| **Установка** | 1 команда | Скачивание + расширения |
| **Запуск** | `jupyter notebook` | Открыть папку |
| **Интерактивность** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Отладка** | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Git** | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Документация** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Для новичков** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |

---

**Выбирайте то, что лучше подходит под вашу задачу!** 🎯
