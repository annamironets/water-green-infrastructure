# 🔄 Руководство по восстановлению системы

## ✅ Проверка целостности проекта

### Шаг 1: Проверка Git-репозитория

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

### Шаг 2: Проверка всех модулей

```bash
# Проверка структуры проекта
git log --oneline --all

# Проверка веток
git branch -a
```

**Ожидаемый результат:**
```
b461b30 Add GitHub summary
89d80a4 Update README with GitHub link
9a37be4 Add GitHub README
3600678 Add final summary report
7c1213f Add GitHub instructions and test runner
1a0085b Initial commit: Water-Green Infrastructure Design System

* main
  remotes/origin/main
```

### Шаг 3: Проверка всех файлов

Все файлы проекта:

#### Исходный код (src/)
- `analysis/` — Анализ участка (3 файла)
- `masterplan/` — Генеральный план (3 файла)
- `detailed/` — Детальное проектирование (3 файла)
- `evaluation/` — Оценка проекта (4 файла)
- `cad_bim/` — CAD/BIM интеграция (0 файлов, нужно создать)
- `utils/` — Вспомогательные модули (3 файла)
- `orchestration.py` — Главный скрипт

#### Тесты (tests/)
- `test_site_analyzer.py`
- `test_masterplan.py`
- `test_detailed.py`
- `test_evaluation.py`
- `test_utils.py`
- `test_orchestration.py`
- `run_tests.py`

#### Документация (docs/)
- `README.md`
- `INSTALLATION.md`
- `QUICK_START.md`
- `START_GUIDE.md`
- `JUPYTER_GUIDE.md`
- `VS_CODE_GUIDE.md`
- `COMPARISON.md`
- `CHOOSE.md`
- `examples.py`
- `GITHUB_INSTRUCTIONS.md`
- `GITHUB_SUMMARY.md`
- `PERENOS.md`
- `FINAL_SUMMARY.md`
- `README_GITHUB.md`

#### Конфигурация
- `requirements.txt`
- `.gitignore`
- `README.md`

---

## 🐛 Восстановление при потере данных

### Сценарий 1: Полное восстановление из Git

```bash
# Переход в папку проекта
cd "C:\AI Agent\Kimi_Agent_Инженерное и архитектурное проектирование\установка-навыков\water-green-infrastructure"

# Восстановление всех файлов из Git
git reset --hard HEAD

# Восстановление зависимостей
pip install -r requirements.txt
```

### Сценарий 2: Восстановление из GitHub

```bash
# Клонирование репозитория
git clone https://github.com/annamironets/water-green-infrastructure.git
cd water-green-infrastructure

# Обновление до последней версии
git fetch origin
git reset --hard origin/main

# Установка зависимостей
pip install -r requirements.txt
```

### Сценарий 3: Восстановление отдельных модулей

```bash
# Восстановление только src/
git checkout HEAD -- src/

# Восстановление только docs/
git checkout HEAD -- docs/

# Восстановление только tests/
git checkout HEAD -- tests/
```

### Сценарий 4: Восстановление конкретных файлов

```bash
# Восстановление конкретного файла
git checkout HEAD -- src/analysis/site_analyzer.py

# Восстановление всех файлов, кроме .gitignore
git checkout HEAD -- .
```

---

## 📊 Статистика проекта

| Компонент | Файлов | Строк кода |
|-----------|--------|------------|
| Исходный код | 18 | ~3500 |
| Тесты | 6 | ~800 |
| Документация | 14 | ~6000 |
| **Всего** | **38** | **~10300** |

---

## 🎯 Проверка после восстановления

### Проверка 1: Структура проекта

```bash
# Проверка наличия всех директорий
dir src /s /b
dir tests /s /b
dir docs /s /b
```

### Проверка 2: Запуск тестов

```bash
python tests/run_tests.py
```

### Проверка 3: Запуск оркестрации

```bash
python src/orchestration.py
```

---

## 📞 Поддержка

При возникновении проблем с восстановлением:
1. Проверьте `git status`
2. Проверьте `git log --oneline`
3. Проверьте наличие всех файлов в `src/`, `tests/`, `docs/`

---

**Готово! Система восстановлена!** 🔄
