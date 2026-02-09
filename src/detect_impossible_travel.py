from utils import load_logs
from config import DATA_PATH, IMPOSSIBLE_TRAVEL_HOURS
from utils import load_logs, save_alerts
from config import DATA_PATH, ALERTS_PATH, IMPOSSIBLE_TRAVEL_HOURS


def detect_impossible_travel():
    df = load_logs(DATA_PATH)
    df = df.sort_values(by=["user", "timestamp"])


    alerts = []

    for user, logs in df.groupby("user"):
        logs = logs.reset_index(drop=True)

        for i in range(1, len(logs)):
            prev = logs.loc[i - 1]
            curr = logs.loc[i]

            time_diff = (curr["timestamp"] - prev["timestamp"]).total_seconds() / 3600

            if prev["country"] != curr["country"] and time_diff <= IMPOSSIBLE_TRAVEL_HOURS:
                alerts.append({
                    "user": user,
                    "from_country": prev["country"],
                    "to_country": curr["country"],
                    "hours_between": round(time_diff, 2)
                })

    return alerts

if __name__ == "__main__":
    alerts = detect_impossible_travel()
    print("\n✈️ Impossible Travel Alerts:")
    for alert in alerts:
        print(alert)
