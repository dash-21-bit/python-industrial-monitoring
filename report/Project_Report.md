# Project Report — Python Industrial Monitoring & Alarm Logging

## 1) Objective
Simulate industrial sensor signals (temperature, pressure, vibration), apply alarm thresholds, and log all readings with alarm status for traceability.

## 2) Tools / Apps Used
- Python 3.11
- VS Code
- Git/GitHub
- CSV logging
- (Pro) pytest, Docker, GitHub Actions

## 3) Requirements
- Generate sensor readings at a fixed interval
- Evaluate alarms based on configurable thresholds
- Persist timestamped readings to CSV
- Provide simple evidence of operation (logs + screenshots)

## 4) Architecture
Simulator → Alarm Engine → Logger → (Optional) reporting/visualisation

## 5) Testing
- Manual: verify that high values trigger alarm strings in console + CSV
- (Pro) Unit tests for alarm logic

## 6) Results
Generated traceable logs; alarms correctly flagged when values exceed thresholds.

## 7) Future Enhancements
- Publish readings via MQTT (links with SCADA dashboard project)
- Add database historian (InfluxDB)
- Add visual dashboard (Grafana/Node-RED/Streamlit)
