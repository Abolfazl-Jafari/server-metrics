from pathlib import Path
import pandas as pd
import argparse

def load_csv(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["timestamp"])
    df = df.sort_values("timestamp").reset_index(drop=True)
    return df

def summary(df: pd.DataFrame) -> pd.DataFrame:
    cols = ["cpu_percent", "ram_percent", "disk_percent"]
    return df[cols].agg(["mean", "min", "max"]).T.round(2)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--csv", default="data/metrics.csv")
    p.add_argument("--last", type=int, default=10, help="چند ردیف آخر را نشان بده")
    args = p.parse_args()

    path = Path(args.csv)
    if not path.exists():
        print(f"CSV not found: {path}")
        return

    df = load_csv(path)
    print("\n=== Summary (mean/min/max) ===")
    print(summary(df))

    print(f"\n=== Last {args.last} rows ===")
    print(df.tail(args.last).to_string(index=False))

if __name__ == "__main__":
    main()
