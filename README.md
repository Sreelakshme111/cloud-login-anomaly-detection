# Cloud Login Anomaly Detection

A Python-based SOC project to detect suspicious cloud login behavior.

## Detections
- Brute force login attempts
- Impossible travel detection

## Tools
- Python
- Pandas
- Log analysis

## How to Run
```bash
pip install pandas
python src/detect_bruteforce.py
python src/detect_impossible_travel.py

## SOC Alert Triage Workflow

This project simulates a real Tier-1 SOC alert lifecycle.

Each generated alert includes:
- Triage status (NEW, INVESTIGATING, CLOSED)
- Analyst comment for investigation context

Alerts are automatically created with a default status of `NEW` and can be updated to reflect analyst review, mimicking real-world SOC operations.
