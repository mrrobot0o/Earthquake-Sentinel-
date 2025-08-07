import os
from pathlib import Path
from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    usgs_realtime_url: str = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_hour.geojson"
    usgs_catalog_url: str = "https://earthquake.usgs.gov/fdsnws/event/1/query.geojson"
    db_path: Path = Path("earthquakes.json")
    model_path: Path = Path("model.keras")
    twilio_sid: str = Field(default="")
    twilio_token: str = Field(default="")
    discord_webhook: str = Field(default="")
    slack_token: str = Field(default="")

settings = Settings()
