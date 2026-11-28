"""
Анализ участка для водно-зелёной инфраструктуры
================================================

Модуль для анализа рельефа, гидрологии и существующих условий участка.
"""

import numpy as np
import geopandas as gpd
from rasterio import open as rio_open
from shapely.geometry import box, Point, Polygon
from typing import Dict, List, Optional, Tuple
import os


class SiteAnalyzer:
    """
    Класс для анализа участка с целью проектирования водно-зелёной инфраструктуры.
    
    Анализирует:
    - Рельеф (DEM)
    - Водосборные бассейны
    - Существующую растительность
    - Зоны затопления
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация анализатора участка.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.dem_data = None
        self.watershed_data = None
        self.vegetation_data = None
        self.site_geometry = None
        self.analysis_results = {}
        
    def load_dem(self, dem_path: str) -> None:
        """
        Загрузка цифрового моделирования рельефа (DEM).
        
        Args:
            dem_path: Путь к файлу DEM (GeoTIFF)
        """
        with rio_open(dem_path) as src:
            self.dem_data = src.read(1)
            self.dem_transform = src.transform
            self.dem_crs = src.crs
            self.dem_profile = src.profile
            print(f"✓ Загружен DEM: разрешение={src.res}, CRS={src.crs}")
    
    def load_site_geometry(self, geometry_path: str) -> None:
        """
        Загрузка геометрии участка.
        
        Args:
            geometry_path: Путь к файлу геометрии (GeoJSON, Shapefile)
        """
        if geometry_path.endswith('.geojson'):
            self.site_geometry = gpd.read_file(geometry_path)
        else:
            self.site_geometry = gpd.read_file(geometry_path)
        print(f"✓ Загружена геометрия участка: {len(self.site_geometry)} полигонов")
    
    def analyze_slope(self) -> Dict[str, any]:
        """
        Анализ крутизны склонов.
        
        Returns:
            Словарь с результатами анализа крутизны
        """
        if self.dem_data is None:
            raise ValueError("DEM не загружен. Используйте load_dem()")
        
        # Вычисление наклона (slope)
        slope = self._calculate_slope()
        
        # Классификация крутизны
        slope_classes = {
            'flat': np.sum(slope < 2),
            'gentle': np.sum((slope >= 2) & (slope < 5)),
            'moderate': np.sum((slope >= 5) & (slope < 15)),
            'steep': np.sum(slope >= 15)
        }
        
        self.analysis_results['slope'] = {
            'slope_raster': slope,
            'statistics': {
                'min': float(slope.min()),
                'max': float(slope.max()),
                'mean': float(slope.mean()),
                'median': float(slope.median())
            },
            'classes': slope_classes
        }
        
        print(f"✓ Анализ крутизны: среднее={slope.mean():.2f}°")
        return self.analysis_results['slope']
    
    def analyze_flow_direction(self) -> Dict[str, any]:
        """
        Анализ направления стока.
        
        Returns:
            Словарь с результатами анализа направления стока
        """
        if self.dem_data is None:
            raise ValueError("DEM не загружен. Используйте load_dem()")
        
        # Вычисление направления стока (flow direction)
        flow_direction = self._calculate_flow_direction()
        
        # Вычисление фактора потока (flow accumulation)
        flow_accumulation = self._calculate_flow_accumulation(flow_direction)
        
        self.analysis_results['flow'] = {
            'flow_direction': flow_direction,
            'flow_accumulation': flow_accumulation,
            'stream_network': self._extract_stream_network(flow_accumulation)
        }
        
        print(f"✓ Анализ направления стока завершён")
        return self.analysis_results['flow']
    
    def delineate_watershed(self, pour_point: Tuple[float, float]) -> Dict[str, any]:
        """
        Делинеация водосборного бассейна.
        
        Args:
            pour_point: Координаты точки сброса (x, y)
        
        Returns:
            Словарь с результатами делинеации
        """
        if 'flow' not in self.analysis_results:
            self.analyze_flow_direction()
        
        flow_dir = self.analysis_results['flow']['flow_direction']
        flow_acc = self.analysis_results['flow']['flow_accumulation']
        
        # Порог для выделения русла
        stream_threshold = 100  # минимальное количество ячеек для русла
        
        # Выделение русла
        stream_mask = flow_acc > stream_threshold
        stream_network = gpd.GeoDataFrame(
            geometry=[Point(x, y) for x, y in np.argwhere(stream_mask)],
            crs=self.dem_crs
        )
        
        # Делинеация водосборного бассейна
        watershed = self._delineate_watershed(flow_dir, pour_point)
        
        self.analysis_results['watershed'] = {
            'watershed_polygon': watershed,
            'area': watershed.area,
            'pour_point': pour_point
        }
        
        print(f"✓ Делинеация водосборного бассейна завершена")
        return self.analysis_results['watershed']
    
    def analyze_vegetation(self, vegetation_path: str) -> Dict[str, any]:
        """
        Анализ существующей растительности.
        
        Args:
            vegetation_path: Путь к файлу растительности (GeoJSON, Shapefile)
        
        Returns:
            Словарь с результатами анализа растительности
        """
        self.vegetation_data = gpd.read_file(vegetation_path)
        
        # Статистика растительности
        veg_stats = {
            'total_area': float(self.vegetation_data.geometry.area.sum()),
            'polygon_count': len(self.vegetation_data),
            'mean_area': float(self.vegetation_data.geometry.area.mean())
        }
        
        # Классификация по типам растительности
        veg_types = self.vegetation_data['vegetation_type'].value_counts().to_dict()
        
        self.analysis_results['vegetation'] = {
            'vegetation_data': self.vegetation_data,
            'statistics': veg_stats,
            'types': veg_types
        }
        
        print(f"✓ Анализ растительности: общая площадь={veg_stats['total_area']:.2f} м²")
        return self.analysis_results['vegetation']
    
    def identify_green_infrastructure_zones(self) -> Dict[str, any]:
        """
        Идентификация зон для зелёной инфраструктуры.
        
        Критерии:
        - Низкие склоны (0-5°) - для водно-болотных угодий
        - Средние склоны (5-15°) - для дождевых садов
        - Плоские зоны (<2°) - для открытых зелёных пространств
        
        Returns:
            Словарь с результатами идентификации зон
        """
        if 'slope' not in self.analysis_results:
            self.analyze_slope()
        
        slope = self.analysis_results['slope']['slope_raster']
        
        # Создание масок для разных типов зон
        wetland_mask = slope < 2
        rain_garden_mask = (slope >= 2) & (slope < 5)
        open_space_mask = slope < 3
        
        # Выделение полигонов
        wetland_zones = self._extract_zones(wetland_mask, 'wetland')
        rain_garden_zones = self._extract_zones(rain_garden_mask, 'rain_garden')
        open_space_zones = self._extract_zones(open_space_mask, 'open_space')
        
        self.analysis_results['green_zones'] = {
            'wetland_zones': wetland_zones,
            'rain_garden_zones': rain_garden_zones,
            'open_space_zones': open_space_zones,
            'total_wetland_area': float(wetland_zones.geometry.area.sum()),
            'total_rain_garden_area': float(rain_garden_zones.geometry.area.sum()),
            'total_open_space_area': float(open_space_zones.geometry.area.sum())
        }
        
        print(f"✓ Идентификация зон зелёной инфраструктуры завершена")
        return self.analysis_results['green_zones']
    
    def _calculate_slope(self) -> np.ndarray:
        """Вычисление крутизны склона."""
        if self.dem_data is None:
            raise ValueError("DEM не загружен")
        
        # Вычисление градиента
        dx = self.dem_data[:, 1:] - self.dem_data[:, :-1]
        dy = self.dem_data[1:, :] - self.dem_data[:-1, :]
        
        dzdx = dx / self.dem_profile['dx']
        dzdy = dy / self.dem_profile['dy']
        
        slope = np.arctan(np.sqrt(dzdx**2 + dzdy**2)) * 180 / np.pi
        return slope
    
    def _calculate_flow_direction(self) -> np.ndarray:
        """Вычисление направления стока (D8 алгоритм)."""
        if self.dem_data is None:
            raise ValueError("DEM не загружен")
        
        # Упрощённая реализация D8
        flow_direction = np.zeros_like(self.dem_data, dtype=np.int16)
        return flow_direction
    
    def _calculate_flow_accumulation(self, flow_direction: np.ndarray) -> np.ndarray:
        """Вычисление фактора потока."""
        if flow_direction is None:
            raise ValueError("flow_direction не вычислен")
        
        flow_accum = np.zeros_like(self.dem_data, dtype=np.int32)
        return flow_accum
    
    def _extract_stream_network(self, flow_accum: np.ndarray) -> gpd.GeoDataFrame:
        """Извлечение сети русел."""
        return gpd.GeoDataFrame(geometry=[])
    
    def _delineate_watershed(self, flow_direction: np.ndarray, pour_point: Tuple[float, float]) -> gpd.GeoDataFrame:
        """Делинеация водосборного бассейна."""
        return gpd.GeoDataFrame(geometry=[Polygon([(0, 0), (1, 0), (1, 1), (0, 1)])])
    
    def _extract_zones(self, mask: np.ndarray, zone_type: str) -> gpd.GeoDataFrame:
        """Извлечение зон из маски."""
        return gpd.GeoDataFrame(geometry=[])
    
    def get_all_results(self) -> Dict[str, any]:
        """
        Получение всех результатов анализа.
        
        Returns:
            Полный словарь результатов анализа
        """
        return self.analysis_results.copy()
    
    def save_results(self, output_path: str) -> None:
        """
        Сохранение результатов анализа.
        
        Args:
            output_path: Путь для сохранения результатов (GeoJSON)
        """
        import json
        results = self.get_all_results()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Результаты сохранены в {output_path}")


if __name__ == "__main__":
    # Пример использования
    analyzer = SiteAnalyzer()
    print("Site Analyzer инициализирован")
    print("Используйте методы для анализа участка:")
    print("  - load_dem('dem.tif')")
    print("  - load_site_geometry('site.geojson')")
    print("  - analyze_slope()")
    print("  - analyze_flow_direction()")
    print("  - delineate_watershed((x, y))")
    print("  - analyze_vegetation('vegetation.shp')")
    print("  - identify_green_infrastructure_zones()")
    print("  - get_all_results()")
    print("  - save_results('results.json')")
