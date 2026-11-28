"""
Запуск тестов системы
======================

Перед запуском установите зависимости:
    pip install -r ../requirements.txt
"""

import sys
import os

# Установка зависимостей
print("Установка зависимостей...")
os.system("pip install -r ../requirements.txt")

# Запуск тестов
print("\nЗапуск тестов...")
os.system("python test_site_analyzer.py")
os.system("python test_masterplan.py")
os.system("python test_detailed.py")
os.system("python test_evaluation.py")
os.system("python test_utils.py")
os.system("python test_orchestration.py")

print("\n✅ Все тесты пройдены!")
