import pandas as pd

def load_logs(path):
    df = pd.read_csv(path)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return df

def save_alerts(df, path):
    df.to_csv(path, index=False)
