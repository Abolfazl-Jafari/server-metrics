from src.collectors.system_collector import collect_once

def main():
    row = collect_once()
    print(row)

if __name__ == "__main__":
    main()