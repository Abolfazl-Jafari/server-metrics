import psutil

def collect_ram():
    return psutil.virtual_memory().percent