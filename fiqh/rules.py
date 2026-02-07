from datetime import date
from typing import Optional, Tuple

from astronomy.hour_angle import solve_hour_angle
from astronomy.solar_noon import solar_noon
from astronomy.solar_position import solar_declination
from fiqh.high_latitude import angle_proportion
from fiqh.methods import PrayerMethod


def compute_fajr_isha(
    d: date,
    latitude: float,
    longitude: float,
    timezone_offset: float,
    method: PrayerMethod,
    sunrise_time: float,
    sunset_time: float,
) -> Tuple[Optional[float], Optional[float]]:
    declination = solar_declination(d)
    noon = solar_noon(d, longitude, timezone_offset)

    fajr_ha = solve_hour_angle(latitude, declination, method.fajr_angle)

    if fajr_ha.exists:
        fajr_time = noon - fajr_ha.hour_angle_degress / 15.0  # pyright: ignore[reportOptionalOperand]
    else:
        fajr_time = None

    if method.isha_fixed_minutes is not None:
        isha_time = sunset_time + method.isha_fixed_minutes / 60.0
    else:
        isha_ha = solve_hour_angle(latitude, declination, method.isha_angle)

        if isha_ha.exists:
            isha_time = noon + isha_ha.hour_angle_degress / 15.0  # pyright: ignore[reportOptionalOperand]
        else:
            isha_time = None

    night_length = (
        sunrise_time - sunset_time + 24
        if sunrise_time < sunset_time
        else sunrise_time - sunset_time
    )

    if fajr_time is None:
        fajr_time = angle_proportion(night_length, method.fajr_angle, sunrise_time)

    if isha_time is None:
        isha_time = angle_proportion(night_length, method.isha_angle, sunset_time)

    return fajr_time, isha_time
