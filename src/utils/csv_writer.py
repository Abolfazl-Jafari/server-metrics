import csv
import os
from pathlib import Path

#محل ذخیره سازی فایل 
csv_path = Path("data/metrics.csv")

def write_row(row: dict):
    """
    csv شامل داده های متریک
    """
    csv_path.parent.mkdir(parents=True,exist_ok=True)

    file_exists = csv_path.is_file()
    
    with open(csv_path, "a" , newline="") as f:
        writer = csv.DictWriter(f, fieldnames=row.keys())
        

        if not file_exists:
            writer.writeheader()

        writer.writerow(row)