"""
Визуализация
============

Модуль для визуализации результатов проектирования водно-зелёной инфраструктуры.
"""

import matplotlib.pyplot as plt
import numpy as np
from typing import Dict, List, Optional, Tuple
import os


class Visualizer:
    """
    Класс для визуализации результатов проектирования.
    
    Функционал:
    - Визуализация зон зелёной инфраструктуры
    - Визуализация гидрологических данных
    - Визуализация экосистемных услуг
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация визуализатора.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.figures = {}
        
    def plot_green_zones(self, 
                         zones: Dict[str, gpd.GeoDataFrame],
                         title: str = "Зоны зелёной инфраструктуры",
                         output_path: str = None) -> None:
        """
        Визуализация зон зелёной инфраструктуры.
        
        Args:
            zones: Словарь с зонами (ключ - тип зоны, значение - GeoDataFrame)
            title: Заголовок графика
            output_path: Путь для сохранения изображения
        """
        fig, axes = plt.subplots(2, 2, figsize=(12, 12))
        
        colors = {
            'wetland': '#4CAF50',
            'green': '#8BC34A',
            'mixed': '#FFC107',
            'built': '#2196F3'
        }
        
        for i, (zone_name, gdf) in enumerate(zones.items()):
            ax = axes[i // 2, i % 2]
            if len(gdf) > 0:
                gdf.plot(ax=ax, color=colors.get(zone_name, 'gray'), 
                         edgecolor='black', linewidth=0.5, alpha=0.7)
            ax.set_title(f'{zone_name}: {len(gdf)} полигонов')
            ax.axis('off')
        
        fig.suptitle(title, fontsize=14)
        plt.tight_layout()
        
        if output_path:
            fig.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"✓ Сохранена визуализация зон: {output_path}")
        
        self.figures['green_zones'] = fig
    
    def plot_hydrology(self, 
                       flow_direction: np.ndarray = None,
                       flow_accumulation: np.ndarray = None,
                       watershed: gpd.GeoDataFrame = None,
                       title: str = "Гидрологический анализ",
                       output_path: str = None) -> None:
        """
        Визуализация гидрологических данных.
        
        Args:
            flow_direction: Направление стока
            flow_accumulation: Фактор потока
            watershed: Водосборный бассейн
            title: Заголовок графика
            output_path: Путь для сохранения изображения
        """
        fig, axes = plt.subplots(1, 3, figsize=(15, 5))
        
        if flow_direction is not None:
            im = axes[0].imshow(flow_direction, cmap='viridis')
            axes[0].set_title('Flow Direction')
            plt.colorbar(im, ax=axes[0])
        
        if flow_accumulation is not None:
            im = axes[1].imshow(flow_accumulation, cmap='plasma')
            axes[1].set_title('Flow Accumulation')
            plt.colorbar(im, ax=axes[1])
        
        if watershed is not None and len(watershed) > 0:
            watershed.plot(ax=axes[2], color='lightblue', edgecolor='darkblue', linewidth=1)
            axes[2].set_title('Watershed')
        
        fig.suptitle(title, fontsize=14)
        plt.tight_layout()
        
        if output_path:
            fig.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"✓ Сохранена визуализация гидрологии: {output_path}")
        
        self.figures['hydrology'] = fig
    
    def plot_ecosystem_services(self, 
                                 services: Dict[str, Dict],
                                 title: str = "Экосистемные услуги",
                                 output_path: str = None) -> None:
        """
        Визуализация экосистемных услуг.
        
        Args:
            services: Словарь с результатами оценки экосистемных услуг
            title: Заголовок графика
            output_path: Путь для сохранения изображения
        """
        fig, axes = plt.subplots(2, 2, figsize=(12, 12))
        
        services_list = list(services.keys())
        n = len(services_list)
        
        for i, service_name in enumerate(services_list):
            ax = axes[i // 2, i % 2]
            service_data = services[service_name]
            
            # Создание диаграммы
            if 'total_carbon_sequestration' in service_data:
                ax.barh(service_name, service_data['total_carbon_sequestration'])
                ax.set_xlabel('kg CO2/year')
            elif 'water_retention_volume' in service_data:
                ax.barh(service_name, service_data['water_retention_volume'])
                ax.set_xlabel('m³')
            elif 'stormwater_reduction_percent' in service_data:
                ax.barh(service_name, service_data['stormwater_reduction_percent'])
                ax.set_xlabel('%')
            elif 'biodiversity_index' in service_data:
                ax.barh(service_name, service_data['biodiversity_index'])
                ax.set_xlabel('Index')
            elif 'sustainability_index' in service_data:
                ax.barh(service_name, service_data['sustainability_index'])
                ax.set_xlabel('Index')
            else:
                ax.text(0.5, 0.5, 'No data', ha='center', va='center')
            
            ax.set_title(f'{service_name}')
            ax.grid(True, axis='x')
        
        fig.suptitle(title, fontsize=14)
        plt.tight_layout()
        
        if output_path:
            fig.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"✓ Сохранена визуализация экосистемных услуг: {output_path}")
        
        self.figures['ecosystem_services'] = fig
    
    def plot_masterplan(self, 
                        masterplan: Dict,
                        title: str = "Генеральный план",
                        output_path: str = None) -> None:
        """
        Визуализация генерального плана.
        
        Args:
            masterplan: Словарь с данными генерального плана
            title: Заголовок графика
            output_path: Путь для сохранения изображения
        """
        fig, axes = plt.subplots(1, 2, figsize=(15, 5))
        
        # Визуализация зон
        zones = masterplan.get('zones', {})
        zone_distributions = masterplan.get('zone_distributions', {})
        
        colors = {
            'wetland': '#4CAF50',
            'green': '#8BC34A',
            'mixed': '#FFC107',
            'built': '#2196F3'
        }
        
        for zone_name, gdf in zone_distributions.items():
            if len(gdf) > 0:
                gdf.plot(ax=axes[0], color=colors.get(zone_name, 'gray'),
                         edgecolor='black', linewidth=0.5, alpha=0.7)
                break
        
        axes[0].set_title('Zone Distribution')
        axes[0].axis('off')
        
        # Визуализация статистики
        axes[1].barh(list(zones.keys()), [zones[k].get('ratio', 0) * 100 for k in zones.keys()])
        axes[1].set_xlabel('Ratio (%)')
        axes[1].set_title('Zone Ratios')
        
        fig.suptitle(title, fontsize=14)
        plt.tight_layout()
        
        if output_path:
            fig.savefig(output_path, dpi=300, bbox_inches='tight')
            print(f"✓ Сохранена визуализация генерального плана: {output_path}")
        
        self.figures['masterplan'] = fig
    
    def get_all_figures(self) -> Dict[str, plt.Figure]:
        """Получение всех сохранённых фигур."""
        return self.figures.copy()
    
    def save_all_figures(self, base_path: str) -> None:
        """
        Сохранение всех фигур.
        
        Args:
            base_path: Базовый путь для сохранения
        """
        for name, fig in self.figures.items():
            filepath = f"{base_path}_{name.replace(' ', '_')}.png"
            fig.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"✓ Сохранена фигура: {filepath}")
            plt.close(fig)


if __name__ == "__main__":
    print("Visualizer инициализирован")
    print("Используйте методы для визуализации:")
    print("  - plot_green_zones(zones, title, output_path)")
    print("  - plot_hydrology(flow_direction, flow_accumulation, watershed, title, output_path)")
    print("  - plot_ecosystem_services(services, title, output_path)")
    print("  - plot_masterplan(masterplan, title, output_path)")
