import random
from dataclasses import dataclass

@dataclass
class Reading:
    temperature_c: float
    pressure_bar: float
    vibration_mm_s: float

def generate_reading() -> Reading:
    # Typical-ish ranges for demonstration (adjust as you like)
    return Reading(
        temperature_c=random.uniform(20, 110),
        pressure_bar=random.uniform(1, 12),
        vibration_mm_s=random.uniform(0.1, 25.0),
    )
