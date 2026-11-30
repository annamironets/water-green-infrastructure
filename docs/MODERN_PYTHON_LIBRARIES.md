# 🐍 Современные версии библиотек для Python 3.14/3.15.2

## ⚠️ Проблема с Python 3.14/3.15.2

### Текущая ситуация

Библиотеки для геоанализа (geopandas, rasterio, shapely) имеют ограничения по версиям Python.

### Рекомендуемые решения

#### Решение 1: Обновление библиотек до современных версий

```powershell
# Обновление всех библиотек до последних стабильных версий
pip install --upgrade --upgrade-strategy only-if-needed -r requirements.txt

# Конкретные версии для Python 3.14/3.15.2
pip install "numpy>=1.26.0,<2.0.0"
pip install "geopandas>=0.14.0,<0.15.0"
pip install "rasterio>=1.4.0,<1.5.0"
pip install "shapely>=2.0.0,<2.1.0"
pip install "matplotlib>=3.9.0,<3.10.0"
```

#### Решение 2: Создание виртуального окружения с Python 3.11

```powershell
# 1. Создание виртуального окружения
python -m venv venv

# 2. Активация
.\venv\Scripts\Activate.ps1

# 3. Установка зависимостей
pip install -r requirements.txt

# 4. Проверка
pip list
```

---

## 📦 Современные версии библиотек

### numpy

| Версия | Python | Статус | Примечания |
|--------|--------|--------|-------------|
| **1.26.0+** | 3.14, 3.15 | ✅ Стабильно | **Рекомендуется** |
| 1.24.0+ | 3.12, 3.13 | ✅ Стабильно | Можно использовать |
| 1.21.0+ | 3.10, 3.11 | ✅ Стабильно | Минимальная |

**Установка:**
```powershell
pip install "numpy>=1.26.0,<2.0.0"
```

### geopandas

| Версия | Python | Статус | Примечания |
|--------|--------|--------|-------------|
| **0.14.0+** | 3.14, 3.15 | ✅ Стабильно | **Рекомендуется** |
| 0.13.0+ | 3.12, 3.13 | ✅ Стабильно | Можно использовать |
| 0.10.0+ | 3.10, 3.11 | ✅ Стабильно | Минимальная |

**Установка:**
```powershell
pip install "geopandas>=0.14.0,<0.15.0"
```

### rasterio

| Версия | Python | Статус | Примечания |
|--------|--------|--------|-------------|
| **1.4.0+** | 3.14, 3.15 | ✅ Стабильно | **Рекомендуется** |
| 1.3.0+ | 3.12, 3.13 | ✅ Стабильно | Можно использовать |
| 1.2.0+ | 3.10, 3.11 | ✅ Стабильно | Минимальная |

**Установка:**
```powershell
pip install "rasterio>=1.4.0,<1.5.0"
```

### shapely

| Версия | Python | Статус | Примечания |
|--------|--------|--------|-------------|
| **2.0.0+** | 3.14, 3.15 | ✅ Стабильно | **Рекомендуется** |
| 1.8.0+ | 3.12, 3.13 | ✅ Стабильно | Можно использовать |
| 1.8.0+ | 3.10, 3.11 | ✅ Стабильно | Минимальная |

**Установка:**
```powershell
pip install "shapely>=2.0.0,<2.1.0"
```

### matplotlib

| Версия | Python | Статус | Примечания |
|--------|--------|--------|-------------|
| **3.9.0+** | 3.14, 3.15 | ✅ Стабильно | **Рекомендуется** |
| 3.8.0+ | 3.12, 3.13 | ✅ Стабильно | Можно использовать |
| 3.5.0+ | 3.10, 3.11 | ✅ Стабильно | Минимальная |

**Установка:**
```powershell
pip install "matplotlib>=3.9.0,<3.10.0"
```

---

## 🚀 Обновление requirements.txt

### Текущий requirements.txt

```txt
numpy>=1.21.0
geopandas>=0.10.0
rasterio>=1.2.0
matplotlib>=3.5.0
shapely>=1.8.0
```

### Обновлённый requirements.txt для Python 3.14/3.15.2

```txt
# Обновлённые зависимости для Python 3.14/3.15.2
numpy>=1.26.0,<2.0.0
geopandas>=0.14.0,<0.15.0
rasterio>=1.4.0,<1.5.0
matplotlib>=3.9.0,<3.10.0
shapely>=2.0.0,<2.1.0
```

### Обновлённый requirements.txt для Python 3.10/3.11

```txt
# Зависимости для Python 3.10/3.11
numpy>=1.21.0,<2.0.0
geopandas>=0.10.0,<0.14.0
rasterio>=1.2.0,<1.4.0
matplotlib>=3.5.0,<3.9.0
shapely>=1.8.0,<2.0.0
```

---

## 🧪 Проверка совместимости

### Шаг 1: Обновление зависимостей

```powershell
# Обновление всех зависимостей
pip install --upgrade --upgrade-strategy only-if-needed -r requirements.txt

# Проверка на конфликты
pip check
```

### Шаг 2: Проверка импорта модулей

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

### Шаг 3: Запуск тестов

```powershell
python tests/run_tests.py
```

---

## 📊 Сравнение версий Python

| Версия Python | Библиотеки | Статус | Рекомендация |
|---------------|------------|--------|---------------|
| **3.10** | ✅ Все работают | Стабильно | **Идеально** |
| **3.11** | ✅ Все работают | Стабильно | **Идеально** |
| **3.12** | ⚠️ Частично | Можно | Обновить библиотеки |
| **3.13** | ⚠️ Частично | Можно | Обновить библиотеки |
| **3.14** | ⚠️ Проблемы | Можно | Обновить библиотеки |
| **3.15** | ⚠️ Проблемы | Можно | Обновить библиотеки |
| **3.15.2** | ⚠️ Проблемы | Можно | Обновить библиотеки |

---

## 🎯 Рекомендации

### Для Python 3.14/3.15.2

1. **Обновите зависимости до современных версий**
2. **Или создайте виртуальное окружение с Python 3.11**

### Команды для обновления

```powershell
# Обновление всех зависимостей
pip install --upgrade --upgrade-strategy only-if-needed -r requirements.txt

# Проверка на конфликты
pip check

# Обновление конкретных библиотек
pip install --upgrade numpy geopandas rasterio matplotlib shapely
```

### Если возникают ошибки

```powershell
# Очистка кэша pip
pip cache purge

# Перезапуск установки
pip install -r requirements.txt --force-reinstall

# Проверка на конфликты
pip list --outdated
```

---

## 📦 Обновлённый requirements.txt

### Для Python 3.14/3.15.2

```txt
# Обновлённые зависимости для Python 3.14/3.15.2
numpy>=1.26.0,<2.0.0
geopandas>=0.14.0,<0.15.0
rasterio>=1.4.0,<1.5.0
matplotlib>=3.9.0,<3.10.0
shapely>=2.0.0,<2.1.0
```

### Для Python 3.10/3.11

```txt
# Зависимости для Python 3.10/3.11
numpy>=1.21.0,<2.0.0
geopandas>=0.10.0,<0.14.0
rasterio>=1.2.0,<1.4.0
matplotlib>=3.5.0,<3.9.0
shapely>=1.8.0,<2.0.0
```

---

## 🚀 Быстрый старт с обновлёнными зависимостями

### Шаг 1: Обновление requirements.txt

```powershell
# Создание обновлённого requirements.txt
cat > requirements.txt << 'EOF'
# Обновлённые зависимости для Python 3.14/3.15.2
numpy>=1.26.0,<2.0.0
geopandas>=0.14.0,<0.15.0
rasterio>=1.4.0,<1.5.0
matplotlib>=3.9.0,<3.10.0
shapely>=2.0.0,<2.1.0
EOF
```

### Шаг 2: Установка зависимостей

```powershell
pip install -r requirements.txt
```

### Шаг 3: Проверка

```powershell
python -c "import geopandas, rasterio, shapely; print('✓ Все библиотеки загружены')"
```

### Шаг 4: Запуск системы

```powershell
python src/orchestration.py
```

---

## 📞 Поддержка

### Проверка текущих версий

```powershell
pip list | findstr /i "geopandas rasterio shapely numpy matplotlib"
```

### Обновление до последних версий

```powershell
pip install --upgrade numpy geopandas rasterio matplotlib shapely
```

### Проверка на конфликты

```powershell
pip check
```

---

**Рекомендуется обновить зависимости до современных версий для Python 3.14/3.15.2!** 🐍
