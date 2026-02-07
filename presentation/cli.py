def format_hour(hour: float) -> str:
    total_minutes = round(hour * 60)
    h = (total_minutes // 60) % 24  # wrap around 24
    m = total_minutes % 60
    return f"{h:02d}:{m:02d}"
