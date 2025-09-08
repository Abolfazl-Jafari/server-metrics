from pathlib import Path
import argparse
import pandas as pd
import matplotlib.pyplot as plt

METRICS = ["cpu_percent", "ram_percent", "disk_percent"]

def load_csv(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["timestamp"])
    return df.sort_values("timestamp").reset_index(drop=True)

def resample(df: pd.DataFrame, rule: str = "1T") -> pd.DataFrame:
    # اگر کاربر گفت raw، اصلاً resample نکن و همان داده خام را برگردان
    if str(rule).lower() == "raw":
        return df

    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
    return (
        df.resample(rule, on="timestamp")
          .mean(numeric_only=True)
          .reset_index()
    )


def plot_metric(df: pd.DataFrame, metric: str, outdir: Path):
    outdir.mkdir(parents=True, exist_ok=True)
    plt.figure()
    plt.plot(df["timestamp"], df[metric])
    plt.xlabel("timestamp"); plt.ylabel(metric); plt.title(f"{metric} over time")
    plt.xticks(rotation=45)
    plt.tight_layout()
    outpath = outdir / f"{metric}.png"
    plt.savefig(outpath); plt.close()
    print(f"Saved: {outpath}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default="data/metrics.csv")
    ap.add_argument("--outdir", default="data/plots")
    ap.add_argument("--metric", choices=METRICS + ["all"], default="all")
    ap.add_argument("--rule", default="1T")
    args = ap.parse_args()

    csv_path = Path(args.csv)                       # ✅
    if not csv_path.exists():
        print(f"CSV not found: {csv_path}"); return

    df = load_csv(csv_path)                         # ✅
    df_r = resample(df, args.rule)

    outdir = Path(args.outdir)
    if args.metric == "all":
        for m in METRICS:
            plot_metric(df_r, m, outdir)
    else:
        plot_metric(df_r, args.metric, outdir)

if __name__ == "__main__":
    main()
