"""
Модуль проектирования генерального плана (Masterplan Design)
===========================================================

Функционал:
- Генеральные планы водно-зелёной инфраструктуры
- Распределение зон (водные, зелёные, смешанные)
- Плотность застройки
- Транзитно-ориентированная застройка
"""

from .masterplan_designer import MasterplanDesigner
from .density_analyzer import DensityAnalyzer
from .transit_oriented_designer import TODDesigner

__all__ = ['MasterplanDesigner', 'DensityAnalyzer', 'TODDesigner']
