from datetime import date
from math import degrees, radians


def deg_to_rad(degrees: float) -> float:
    return radians(degrees)


def rad_to_deg(radians: float) -> float:
    return degrees(radians)


def day_of_year(d: date) -> int:
    return d.timetuple().tm_yday


def normalize_hour(hour: float) -> float:
    return hour % 24
