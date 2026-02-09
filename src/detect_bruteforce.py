import pandas as pd

from utils import load_logs
from config import (
    DATA_PATH,
    BRUTE_FORCE_THRESHOLD,
    TRIAGE_DEFAULT_STATUS,
    TRIAGE_DEFAULT_COMMENT
)

from utils import save_alerts
from config import ALERTS_PATH


def detect_bruteforce():
    df = load_logs(DATA_PATH)
    failed = df[df["login_status"] == "FAIL"]

    alerts = (
        failed.groupby(["user", "ip"])
        .size()
        .reset_index(name="fail_count")
    )

    suspicious = alerts[alerts["fail_count"] >= BRUTE_FORCE_THRESHOLD]
    # SOC triage fields
    suspicious["triage_status"] = TRIAGE_DEFAULT_STATUS
    suspicious["analyst_comment"] = TRIAGE_DEFAULT_COMMENT
    return suspicious

if __name__ == "__main__":
    alerts = detect_bruteforce()
    save_alerts(alerts, ALERTS_PATH)
    print("\n🚨 Brute Force Alerts:")
    print(alerts)

