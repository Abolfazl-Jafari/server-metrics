from pathlib import Path
import csv

# مسیر پیش‌فرض فایل CSV
CSV_PATH = Path("data/metrics.csv")

def write_row(row: dict, path: Path = CSV_PATH):
    """
    یک دیکشنری row (با کلیدهای ثابت) را به CSV اضافه می‌کنه.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = path.exists()

    with path.open("a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=row.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)
