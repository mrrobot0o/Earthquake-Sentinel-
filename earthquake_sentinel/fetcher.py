import asyncio, aiohttp, logging, json
from datetime import datetime
from typing import List, Dict

logger = logging.getLogger(__name__)

class RealtimeFetcher:
    @staticmethod
    async def _fetch(session, url):
        async with session.get(url) as resp:
            resp.raise_for_status()
            return await resp.json()

    @classmethod
    async def get_hourly_events(cls) -> List[Dict]:
        async with aiohttp.ClientSession() as session:
            data = await cls._fetch(session, "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_hour.geojson")
        return [cls._json_to_record(f) for f in data["features"]]

    @staticmethod
    def _json_to_record(feature: Dict) -> Dict:
        props = feature["properties"]
        coords = feature["geometry"]["coordinates"]
        return {
            "id": props["ids"].split(",")[0],
            "time": datetime.utcfromtimestamp(props["time"]/1000),
            "latitude": coords[1],
            "longitude": coords[0],
            "depth": coords[2],
            "mag": props["mag"],
            "place": props["place"],
            "type": props["type"]
        }
