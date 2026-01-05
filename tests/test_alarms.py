from src.alarms import AlarmConfig, evaluate_alarms
from src.simulator import Reading

def test_temp_alarm_triggers():
    cfg = AlarmConfig(temp_hi=85.0)
    alarms = evaluate_alarms(Reading(90.0, 5.0, 1.0), cfg)
    assert "TEMP_HIGH" in alarms

def test_normal_when_below_thresholds():
    cfg = AlarmConfig()
    alarms = evaluate_alarms(Reading(30.0, 2.0, 0.5), cfg)
    assert alarms == []
