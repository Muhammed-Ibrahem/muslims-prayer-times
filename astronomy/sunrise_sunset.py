from dataclasses import dataclass
from datetime import date

from astronomy.contants import DEGREES_PER_HOUR, SUNRISE_ALTITUDE_DEGREES
from astronomy.hour_angle import solve_hour_angle
from astronomy.solar_noon import solar_noon
from astronomy.solar_position import solar_declination
from astronomy.utils import normalize_hour


@dataclass(frozen=True)
class SunriseSunset:
    sunrise: float | None
    sunset: float | None
    exists: bool


def compute_sunrise_sunset(
    d: date, latitude: float, longitude: float, timezone_offset: float
) -> SunriseSunset:
    declination = solar_declination(d)
    noon = solar_noon(d, longitude, timezone_offset)

    ha_result = solve_hour_angle(
        latitude=latitude, declination=declination, altitude=SUNRISE_ALTITUDE_DEGREES
    )

    if not ha_result.exists:
        return SunriseSunset(sunrise=None, sunset=None, exists=False)

    hour_offset = ha_result.hour_angle_degress / DEGREES_PER_HOUR  # pyright: ignore[reportOptionalOperand]

    sunrise = noon - hour_offset
    sunset = noon + hour_offset

    return SunriseSunset(
        sunrise=normalize_hour(sunrise), sunset=normalize_hour(sunset), exists=True
    )
