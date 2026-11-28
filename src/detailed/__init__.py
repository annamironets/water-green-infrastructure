"""
Модуль детального проектирования (Detailed Design)
=================================================

Функционал:
- Проектирование улиц (street-design)
- Проектирование общественных пространств (public-space-design)
- BIM/CAD интеграция (architectural-design-workflow)
"""

from .street_designer import StreetDesigner
from .public_space_designer import PublicSpaceDesigner
from .architectural_designer import ArchitecturalDesigner

__all__ = ['StreetDesigner', 'PublicSpaceDesigner', 'ArchitecturalDesigner']
