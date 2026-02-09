import sys
from utils import load_logs
from config import DATA_PATH

def build_attack_timeline(target_user=None):
    df = load_logs(DATA_PATH)
    df = df.sort_values(by=["user", "timestamp"])

    users = [target_user] if target_user else df["user"].unique()

    for user in users:
        user_logs = df[df["user"] == user]

        if user_logs.empty:
            print(f"\n❌ No logs found for user: {user}")
            continue

        print("\n" + "=" * 40)
        print(f"🧑 User Attack Timeline: {user}")
        print("=" * 40)

        for _, row in user_logs.iterrows():
            time = row["timestamp"].strftime("%Y-%m-%d %H:%M")
            status = row["login_status"]
            country = row["country"]
            ip = row["ip"]

            print(f"[{time}] {status} login from {country} (IP: {ip})")

        print("\n🔍 Investigation note:")
        print("Review failed attempts, location changes, and timing anomalies.")

if __name__ == "__main__":
    user = sys.argv[1] if len(sys.argv) > 1 else None
    build_attack_timeline(user)
