from src.collectors.psutil_collectors import collect_cpu

def main():
    print("CPU Usage:", collect_cpu(), "%")

if __name__ == "__main__":
    main()
