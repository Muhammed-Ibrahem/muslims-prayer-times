from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class PrayerTimes:
    fajr: float
    sunrise: float
    dhuhr: float
    asr: float
    maghrib: float
    isha: float
    metadata: Dict | None = None


@dataclass(frozen=True)
class GeoLocation:
    latitude: float
    longitude: float
    timezone_offset: float
