from datetime import date

from astronomy.contants import DEGREES_PER_HOUR, MINUTES_PER_HOUR
from astronomy.solar_position import equation_of_time


def solar_noon(d: date, longitude: float, timezone_offset: float) -> float:
    eot_minutes = equation_of_time(d)

    longitude_correction = longitude / DEGREES_PER_HOUR
    eot_correction = eot_minutes / MINUTES_PER_HOUR

    return 12.0 + timezone_offset - longitude_correction - eot_correction
