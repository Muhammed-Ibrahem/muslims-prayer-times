from datetime import date
from math import atan, tan

from astronomy.hour_angle import HourAngleResult, solve_hour_angle
from astronomy.solar_noon import solar_noon
from astronomy.solar_position import solar_declination
from astronomy.utils import deg_to_rad, rad_to_deg


def compute_asr(
    d: date,
    latitude: float,
    longitude: float,
    timezone_offset: float,
    shadow_ratio: float = 1.0,
) -> float:
    declination = solar_declination(d)
    noon = solar_noon(d, longitude, timezone_offset)

    lat_rad = deg_to_rad(latitude)
    dec_rad = deg_to_rad(declination)

    asr_altitude_rad = atan(1 / (shadow_ratio + tan(abs(lat_rad - dec_rad))))
    asr_altitude_deg = rad_to_deg(asr_altitude_rad)

    ha_result: HourAngleResult = solve_hour_angle(
        latitude, declination, asr_altitude_deg
    )

    if not ha_result.exists:
        return noon

    hour_offset = ha_result.hour_angle_degress / 15.0  # pyright: ignore[reportOptionalOperand]

    asr_time = noon + hour_offset

    return asr_time
