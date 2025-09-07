from src.collectors.system_collector import collect_once
from src.utils.csv_writer import write_row

def main():
    row = collect_once()
    print("collected row",row)
    write_row(row)
    print("Row written to data/metrics.csv")

if __name__ == "__main__":
    main()