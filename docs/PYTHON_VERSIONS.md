# 🐍 Версии Python и совместимость

## ⚠️ Проблема с Python 3.15.2

### Текущая ситуация

Система разработана для **Python 3.15.2**, но некоторые библиотеки могут не поддерживать такую новую версию.

### Рекомендуемые версии Python

| Версия | Статус | Рекомендация |
|--------|--------|---------------|
| **Python 3.10** | ✅ Стабильная | **Рекомендуется** |
| **Python 3.11** | ✅ Стабильная | **Рекомендуется** |
| **Python 3.12** | ⚠️ Частично | Можно использовать |
| **Python 3.13** | ⚠️ Частично | Можно использовать |
| **Python 3.14** | ⚠️ Проблемы | Не рекомендуется |
| **Python 3.15** | ⚠️ Проблемы | Не рекомендуется |
| **Python 3.15.2** | ⚠️ Проблемы | **Текущая версия** |

---

## 🛠️ Решение: Создание виртуального окружения

### Шаг 1: Установка Python 3.10 или 3.11

#### Вариант А: Скачать с python.org

1. Перейдите на: https://www.python.org/downloads/
2. Скачайте **Python 3.10.12** или **Python 3.11.9**
3. Установите, отметив "Add Python to PATH"

#### Вариант Б: Использовать Anaconda

```powershell
# Установка Anaconda
conda create -n watergreen python=3.10
conda activate watergreen
```

### Шаг 2: Создание виртуального окружения

```powershell
# Создание виртуального окружения
python -m venv venv

# Активация виртуального окружения
# Для PowerShell:
.\venv\Scripts\Activate.ps1

# Для Command Prompt:
venv\Scripts\activate.bat
```

### Шаг 3: Установка зависимостей

```powershell
# Установка всех зависимостей
pip install -r requirements.txt

# Проверка установленных пакетов
pip list
```

### Шаг 4: Запуск системы

```powershell
# Запуск системы из виртуального окружения
python src/orchestration.py
```

---

## 📦 Обновление requirements.txt

### Текущие зависимости

```txt
numpy>=1.21.0
geopandas>=0.10.0
rasterio>=1.2.0
matplotlib>=3.5.0
shapely>=1.8.0
```

### Рекомендуемые версии для Python 3.10/3.11

```txt
numpy>=1.21.0,<2.0.0
geopandas>=0.10.0,<0.14.0
rasterio>=1.2.0,<1.4.0
matplotlib>=3.5.0,<3.9.0
shapely>=1.8.0,<2.0.0
```

### Установка конкретных версий

```powershell
pip install "numpy<2.0.0"
pip install "geopandas<0.14.0"
pip install "rasterio<1.4.0"
pip install "matplotlib<3.9.0"
pip install "shapely<2.0.0"
```

---

## 🧪 Проверка совместимости

### Проверка 1: Установка зависимостей

```powershell
# Проверка установки
pip install -r requirements.txt

# Проверка на ошибки
pip install -r requirements.txt --dry-run
```

### Проверка 2: Импорт модулей

```python
import sys
print(f"Python version: {sys.version}")

import numpy
print(f"numpy version: {numpy.__version__}")

import geopandas
print(f"geopandas version: {geopandas.__version__}")

import rasterio
print(f"rasterio version: {rasterio.__version__}")

import matplotlib
print(f"matplotlib version: {matplotlib.__version__}")

import shapely
print(f"shapely version: {shapely.__version__}")
```

### Проверка 3: Запуск тестов

```powershell
python tests/run_tests.py
```

---

## 🎯 Рекомендации

### Если у вас Python 3.15.2

1. **Создайте виртуальное окружение с Python 3.10 или 3.11**
2. **Или обновите зависимости до последних версий**

### Команды для обновления зависимостей

```powershell
# Обновление всех зависимостей до последних версий
pip install --upgrade --upgrade-strategy only-if-needed -r requirements.txt

# Проверка на совместимость
pip check
```

### Если возникают ошибки

```powershell
# Очистка кэха pip
pip cache purge

# Перезапуск установки
pip install -r requirements.txt --force-reinstall

# Проверка на конфликты
pip list --outdated
```

---

## 📊 Сравнение версий Python

| Версия | Библиотеки | Рекомендация |
|--------|------------|---------------|
| **3.10** | ✅ Все работают | **Идеально** |
| **3.11** | ✅ Все работают | **Идеально** |
| **3.12** | ⚠️ Некоторые проблемы | Можно использовать |
| **3.13** | ⚠️ Некоторые проблемы | Можно использовать |
| **3.14** | ⚠️ Проблемы с geopandas | Не рекомендуется |
| **3.15** | ⚠️ Проблемы с rasterio | Не рекомендуется |
| **3.15.2** | ⚠️ Проблемы с многими | **Избегайте** |

---

## 🚀 Быстрый старт с Python 3.10

### Шаг 1: Установка Python 3.10

```powershell
# Скачайте Python 3.10.12 с python.org
# Или используйте winget:
winget install Python.Python.3.10
```

### Шаг 2: Создание виртуального окружения

```powershell
# Создание venv
python -m venv venv

# Активация
.\venv\Scripts\Activate.ps1
```

### Шаг 3: Установка зависимостей

```powershell
pip install -r requirements.txt
```

### Шаг 4: Запуск системы

```powershell
python src/orchestration.py
```

---

## 📞 Поддержка

При возникновении проблем:
1. Проверьте версию Python: `python --version`
2. Проверьте зависимости: `pip list`
3. Проверьте на конфликты: `pip check`
4. Обновите зависимости: `pip install --upgrade -r requirements.txt`

---

**Рекомендуется использовать Python 3.10 или 3.11 для максимальной совместимости!** 🐍
