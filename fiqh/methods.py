from dataclasses import dataclass


@dataclass(frozen=True)
class PrayerMethod:
    name: str
    fajr_angle: float
    isha_angle: float
    isha_fixed_minutes: float | None = None


MWL = PrayerMethod("Muslim World League", fajr_angle=-18.0, isha_angle=-17.0)
ISNA = PrayerMethod("ISNA", fajr_angle=-15.0, isha_angle=-15.0)
EGYPT = PrayerMethod("Egyptian", fajr_angle=-19.5, isha_angle=-17.5)
UmmAlQura = PrayerMethod(
    "Umm al-Qura", fajr_angle=-18.5, isha_angle=0.0, isha_fixed_minutes=90
)
