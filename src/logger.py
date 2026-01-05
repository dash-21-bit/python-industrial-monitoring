import csv
from datetime import datetime, timezone
from pathlib import Path
from .simulator import Reading

HEADER = ["timestamp_utc", "temperature_c", "pressure_bar", "vibration_mm_s", "status"]

def init_csv(path: Path) -> None:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(HEADER)

def append_row(path: Path, r: Reading, alarms: list[str]) -> None:
    status = "NORMAL" if not alarms else "|".join(alarms)
    with path.open("a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([
            datetime.now(timezone.utc).isoformat(),
            f"{r.temperature_c:.2f}",
            f"{r.pressure_bar:.2f}",
            f"{r.vibration_mm_s:.2f}",
            status
        ])
