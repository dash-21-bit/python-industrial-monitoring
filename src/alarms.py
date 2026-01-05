from dataclasses import dataclass
from .simulator import Reading

@dataclass
class AlarmConfig:
    temp_hi: float = 85.0
    pressure_hi: float = 9.0
    vibration_hi: float = 15.0

def evaluate_alarms(r: Reading, cfg: AlarmConfig) -> list[str]:
    alarms: list[str] = []
    if r.temperature_c >= cfg.temp_hi:
        alarms.append("TEMP_HIGH")
    if r.pressure_bar >= cfg.pressure_hi:
        alarms.append("PRESSURE_HIGH")
    if r.vibration_mm_s >= cfg.vibration_hi:
        alarms.append("VIBRATION_HIGH")
    return alarms
