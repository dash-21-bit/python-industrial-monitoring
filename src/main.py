import time
from pathlib import Path
from .simulator import generate_reading
from .alarms import AlarmConfig, evaluate_alarms
from .logger import init_csv, append_row

def run(loop_seconds: float = 2.0, iterations: int = 50) -> None:
    out = Path("data/logs.csv")
    init_csv(out)
    cfg = AlarmConfig()

    for _ in range(iterations):
        r = generate_reading()
        alarms = evaluate_alarms(r, cfg)
        append_row(out, r, alarms)
        print(f"{r} => {alarms if alarms else ['NORMAL']}")
        time.sleep(loop_seconds)

if __name__ == "__main__":
    run()
