from dataclasses import dataclass
from math import acos, cos, sin

from astronomy.utils import deg_to_rad, rad_to_deg


@dataclass(frozen=True)
class HourAngleResult:
    exists: bool
    hour_angle_degress: float | None


def solve_hour_angle(
    latitude: float, declination: float, altitude: float
) -> HourAngleResult:
    lat_rad = deg_to_rad(latitude)
    dec_rad = deg_to_rad(declination)
    alt_rad = deg_to_rad(altitude)

    numertator = sin(alt_rad) - sin(lat_rad) * sin(dec_rad)

    denominator = cos(lat_rad) * cos(dec_rad)

    if denominator == 0:
        return HourAngleResult(False, None)

    cos_h = numertator / denominator

    if cos_h < -1.0 or cos_h > 1.0:
        return HourAngleResult(False, None)

    h_rad = acos(cos_h)
    h_deg = rad_to_deg(h_rad)

    return HourAngleResult(True, h_deg)
