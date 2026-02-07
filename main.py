from datetime import date

from application.calculator import compute_prayer_times
from application.models import GeoLocation
from fiqh.methods import EGYPT
from presentation.cli import format_hour


def main():
    print("=== Offline Prayer Times CLI ===\n")

    location = GeoLocation(
        latitude=31.220903507528156,
        longitude=30.001264942022626,
        timezone_offset=2.0,  # UTC+2
    )

    today = date.today()

    method = EGYPT

    prayers = compute_prayer_times(today, location, method, asr_shadow_ratio=1.0)

    print(f"Location: {location.latitude}, {location.longitude}")
    print(f"Date: {today}")
    print(f"Method: {method.name}\n")

    print(f"Fajr    : {format_hour(prayers.fajr)}")
    print(f"Sunrise : {format_hour(prayers.sunrise)}")
    print(f"Dhuhr   : {format_hour(prayers.dhuhr)}")
    print(f"Asr     : {format_hour(prayers.asr)}")
    print(f"Maghrib : {format_hour(prayers.maghrib)}")
    print(f"Isha    : {format_hour(prayers.isha)}")


if __name__ == "__main__":
    main()
