from datetime import date

from application.models import GeoLocation, PrayerTimes
from astronomy.solar_noon import solar_noon
from astronomy.sunrise_sunset import SunriseSunset, compute_sunrise_sunset
from fiqh.asr import compute_asr
from fiqh.methods import PrayerMethod
from fiqh.rules import compute_fajr_isha


def compute_prayer_times(
    d: date, location: GeoLocation, method: PrayerMethod, asr_shadow_ratio: float = 1.0
) -> PrayerTimes:
    sunrise_sunset: SunriseSunset = compute_sunrise_sunset(
        d, location.latitude, location.longitude, location.timezone_offset
    )

    sunrise = sunrise_sunset.sunrise
    sunset = sunrise_sunset.sunset

    noon = solar_noon(d, location.longitude, location.timezone_offset)
    dhuhr = noon

    fajr, isha = compute_fajr_isha(
        d,
        location.latitude,
        location.longitude,
        location.timezone_offset,
        method,
        sunrise,  # pyright: ignore[reportArgumentType]
        sunset,  # pyright: ignore[reportArgumentType]
    )

    asr = compute_asr(
        d,
        location.latitude,
        location.longitude,
        location.timezone_offset,
        asr_shadow_ratio,
    )

    maghrib = sunset

    metadata = {"method": method.name, "asr_ratio": asr_shadow_ratio}

    return PrayerTimes(fajr, sunrise, dhuhr, asr, maghrib, isha, metadata)  # pyright: ignore[reportArgumentType]
