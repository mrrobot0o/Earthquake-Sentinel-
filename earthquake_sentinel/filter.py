from typing import List, Dict, Tuple
import datetime

class QuakeFilter:
    @staticmethod
    def by_polygon(records: List[Dict], polygon: List[Tuple[float,float]]) -> List[Dict]:
        from shapely.geometry import Point, Polygon
        poly = Polygon(polygon)
        return [r for r in records if poly.contains(Point(r["longitude"], r["latitude"]))]

    @staticmethod
    def by_time(records: List[Dict], start: datetime.datetime, end: datetime.datetime):
        return [r for r in records if start <= r["time"] <= end]
