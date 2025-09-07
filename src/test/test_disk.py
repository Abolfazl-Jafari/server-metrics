from src.collectors.disk_collector import collect_disk
def main():
    print("Disk Usage:", collect_disk(), "%")
if __name__ == "__main__":
    main()