from datetime import date
from math import cos, sin

from astronomy.contants import DAYS_PER_YEAR, EARTH_OBLIQUITY_DEGREES, MARCH_EQUINOX_DAY
from astronomy.utils import day_of_year, deg_to_rad, rad_to_deg


def solar_declination(d: date) -> float:
    N = day_of_year(d)

    mean_anomaly = (360.0 / DAYS_PER_YEAR) * (N - MARCH_EQUINOX_DAY)

    declination_rad = sin(deg_to_rad(mean_anomaly)) * deg_to_rad(
        EARTH_OBLIQUITY_DEGREES
    )

    return rad_to_deg(declination_rad)


def equation_of_time(d: date) -> float:
    N = day_of_year(d)

    B = deg_to_rad((360.0 / DAYS_PER_YEAR) * (N - MARCH_EQUINOX_DAY))

    return 9.87 * sin(2 * B) - 7.53 * cos(B) - 1.5 * sin(B)
