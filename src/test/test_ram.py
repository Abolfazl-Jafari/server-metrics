from src.collectors.memmory_collector import collect_ram
def main():
    print("RAM Usage:", collect_ram() ,"%")
if __name__ == "__main__":
    main()