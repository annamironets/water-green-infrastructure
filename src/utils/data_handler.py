"""
Работа с данными
================

Модуль для загрузки, обработки и сохранения геоданных.
"""

import json
import geopandas as gpd
from typing import Dict, List, Optional, Tuple
import os


class DataHandler:
    """
    Класс для работы с геоданными.
    
    Функционал:
    - Загрузка данных из различных форматов
    - Сохранение данных
    - Объединение данных
    """
    
    def __init__(self, project_dir: str = "data"):
        """
        Инициализация обработчика данных.
        
        Args:
            project_dir: Путь к директории проекта
        """
        self.project_dir = project_dir
        self.data = {}
        
    def load_geojson(self, filepath: str) -> gpd.GeoDataFrame:
        """
        Загрузка GeoJSON файла.
        
        Args:
            filepath: Путь к файлу GeoJSON
        
        Returns:
            GeoDataFrame
        """
        gdf = gpd.read_file(filepath)
        self.data['geojson'] = filepath
        print(f"✓ Загружен GeoJSON: {filepath}")
        return gdf
    
    def load_shapefile(self, filepath: str) -> gpd.GeoDataFrame:
        """
        Загрузка Shapefile.
        
        Args:
            filepath: Путь к Shapefile
        
        Returns:
            GeoDataFrame
        """
        gdf = gpd.read_file(filepath)
        self.data['shapefile'] = filepath
        print(f"✓ Загружен Shapefile: {filepath}")
        return gdf
    
    def load_json(self, filepath: str) -> Dict:
        """
        Загрузка JSON файла.
        
        Args:
            filepath: Путь к JSON файлу
        
        Returns:
            Словарь с данными
        """
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        self.data['json'] = filepath
        print(f"✓ Загружен JSON: {filepath}")
        return data
    
    def save_geojson(self, gdf: gpd.GeoDataFrame, filepath: str) -> None:
        """
        Сохранение GeoDataFrame в GeoJSON.
        
        Args:
            gdf: GeoDataFrame для сохранения
            filepath: Путь для сохранения
        """
        gdf.to_file(filepath, driver='GeoJSON')
        self.data['saved_geojson'] = filepath
        print(f"✓ Сохранен GeoJSON: {filepath}")
    
    def save_json(self, data: Dict, filepath: str) -> None:
        """
        Сохранение данных в JSON.
        
        Args:
            data: Данные для сохранения
            filepath: Путь для сохранения
        """
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        self.data['saved_json'] = filepath
        print(f"✓ Сохранен JSON: {filepath}")
    
    def merge_geodataframes(self, *gdfs: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
        """
        Объединение GeoDataFrames.
        
        Args:
            *gdfs: GeoDataFrames для объединения
        
        Returns:
            Объединённый GeoDataFrame
        """
        if len(gdfs) == 0:
            return gpd.GeoDataFrame(geometry=[])
        
        merged = gdfs[0]
        for gdf in gdfs[1:]:
            merged = merged.merge(gdf, how='outer', suffixes=('_left', '_right'))
        
        print(f"✓ Объединено {len(gdfs)} GeoDataFrames")
        return merged
    
    def get_all_data(self) -> Dict:
        """Получение всех загруженных данных."""
        return self.data.copy()
    
    def clear_data(self) -> None:
        """Очистка загруженных данных."""
        self.data = {}
        print("✓ Данные очищены")


if __name__ == "__main__":
    print("Data Handler инициализирован")
    print("Используйте методы для работы с данными:")
    print("  - load_geojson('file.geojson')")
    print("  - load_shapefile('file.shp')")
    print("  - load_json('file.json')")
    print("  - save_geojson(gdf, 'output.geojson')")
    print("  - save_json(data, 'output.json')")
    print("  - merge_geodataframes(*gdfs)")
