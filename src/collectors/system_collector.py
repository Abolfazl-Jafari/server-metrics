from datetime import datetime, UTC
from src.collectors.psutil_collectors import collect_cpu
from src.collectors.memmory_collector import collect_ram
from src.collectors.disk_collector import collect_disk

def collect_once():
    return{
        "timestamp": datetime.now(UTC).isoformat(),
        "cpu_percent":collect_cpu(),
        "ram_percent": collect_ram(),
        "disk_percent": collect_disk()
    }