import time
from src.collectors.system_collector import collect_once
from src.utils.csv_writer import write_row

def run_logger(interval: int = 5):
    """
    هر ۵ ثانیه یک متریک ها رو جمع آوری میکنه
    """
    print(f"Logger started. writing every {interval} seconds...")
    while True:
        row = collect_once()
        print("collected:" , row)
        time.sleep(interval)