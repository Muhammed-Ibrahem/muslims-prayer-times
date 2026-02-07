from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class HighLatitudeRule:
    name: str
    fallback_fn: Callable[[float, float, float], float]


def angle_proportion(night_length: float, angle: float, reference_time: float) -> float:
    portion = abs(angle) / 60.0

    return (
        reference_time + night_length * portion
        if reference_time >= 12
        else reference_time - night_length * portion
    )


def middle_of_night(night_length: float, angle: float, reference_time: float) -> float:
    return (
        reference_time - night_length / 2
        if reference_time < 12
        else reference_time + night_length / 2
    )
