import time
import argparse
import sys
from pathlib import Path
from src.collectors.system_collector import collect_once
from src.utils.csv_writer import write_row, CSV_PATH

def run_logger(interval: int = 5, count: int | None = None):
    """
    هر interval ثانیه یک‌بار لاگ می‌نویسد.
    اگر count داده شود، فقط همان تعداد بار می‌نویسد و خارج می‌شود.
    """
    abs_path = Path(CSV_PATH).resolve()
    print(f"Logger started. python={sys.executable}")
    print(f"Will write to: {abs_path}")
    print(f"interval={interval}s, count={'infinite' if count is None else count}")

    writes = 0
    try:
        while True:
            row = collect_once()
            print("Collected:", row)
            write_row(row)
            writes += 1
            print(f"WROTE ✓ ({writes}) -> {abs_path}")
            if count is not None and writes >= count:
                print("Done (hit count). Exiting.")
                return
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\nLogger stopped by user.")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--interval", type=int, default=2)
    ap.add_argument("--count", type=int, default=None)  # ← اختیاری
    args = ap.parse_args()
    run_logger(interval=args.interval, count=args.count)

if __name__ == "__main__":
    main()
